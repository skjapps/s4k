using System.Collections;
using System.Collections.Generic;
using UnityEngine;

/// <summary>
/// Player control and animation.
/// </summary>
public class PlayerController : MonoBehaviour
{
    /// <summary>
    /// Max horizontal speed of the player.
    /// </summary>
    public bool controlEnabled = false;
    // Variables to control movement and jumping
    public float moveSpeed = 10f;
    public float jumpForce = 10f;
    public LayerMask groundLayer;

    private Rigidbody2D rb;
    private bool isGrounded;

    public SpriteRenderer spriteRenderer;
    public Animator animator; // Reference to the Animator component

    // Interaction Function
    public GameObject InteractCircle;
    public float interactHoldTimeAmount;
    private float interactHoldTimer;
    private bool isInteracting;

    public float pushForce = 10f; // Adjust the force as needed
    public Vector3 boxSize = new Vector3(1f, 1f, 1f); // Adjust the size of the box


    // Sound effects
    public AudioSource audioSrc;
    public AudioClip LongPressActionSound;
    public AudioClip ShortPressActionSound;
        

    // Start is called before the first frame update
    void Start()
    {
        // Get rigidbody 2D
        rb = GetComponent<Rigidbody2D>();

        // Get the Animator component if not assigned
        if (animator == null) 
        {
            animator = GetComponent<Animator>();
        }
        // Wait for camera pan out
        // Maybe add logic to know if the scene was just loaded (default)
        StartCoroutine(ChangeAnimationWithDelay(1f, "PlayerIdle"));   

        // Invoke toggle control on
        StartCoroutine(ToggleControls(3.0f));
        Debug.Log(controlEnabled);
    }

    // Update is called once per frame
    void Update()
    {
        if (controlEnabled)
        {
            // Movement
            // Check if the object is grounded
            isGrounded = Physics2D.Raycast(transform.position, Vector2.down, 0.1f, groundLayer);

            // Move left and right
            float moveInput = Input.GetAxis("Horizontal");
            if (moveInput > 0.01f)
            {
                spriteRenderer.flipX = false;
                // Play movement animation
                animator.Play("PlayerMove");
            }
            else if (moveInput < -0.01f)
            {
                spriteRenderer.flipX = true;
                animator.Play("PlayerMove");
            }
            else
                animator.Play("PlayerIdle");
            rb.velocity = new Vector2(moveInput * moveSpeed, rb.velocity.y);

            // Interact feature
            if (Input.GetKeyDown(KeyCode.Space))
            {
                // Key pressed, start interacting
                isInteracting = true;
                interactHoldTimer = Time.time;
            }
            
            // Key is being held
            if (isInteracting)
            {
                // Animating circle
                InteractCircle.GetComponent<InteractCircleController>().fillAmount = Mathf.Clamp01(Time.time - interactHoldTimer);

                // Key released
                if (Input.GetKeyUp(KeyCode.Space))
                {
                    float holdDuration = Time.time - interactHoldTimer;
                    // Un-animating circle
                    InteractCircle.GetComponent<InteractCircleController>().fillAmount = 0;

                    if (holdDuration >= interactHoldTimeAmount)
                    {
                        // Key was held for long enough, perform action
                        PerformLongHoldAction();
                    }
                    else
                    {
                        // Play button press animation (IMPROVE???)
                        InteractCircle.GetComponent<InteractCircleController>().PlayButtonPressAnimation();
                        // Key was released early, perform different action
                        PerformShortHoldAction();
                    }
                    // Reset interaction state
                    isInteracting = false;
                }
            }
        }
    }
    void PerformLongHoldAction()
    {
        Debug.Log("Long hold action performed.");
        // long hold action logic

        // Play sound 
        audioSrc.clip = LongPressActionSound;
        audioSrc.Play();

        PushBlocks();
    }

    void PerformShortHoldAction()
    {
        Debug.Log("Short hold action performed.");
        // short hold action logic

        // Play sound 
        audioSrc.clip = ShortPressActionSound;
        audioSrc.Play();

        
    }

    void PushBlocks()
    {
        Collider2D[] colliders = Physics2D.OverlapBoxAll(transform.position, boxSize, 0f);

        foreach (Collider2D collider in colliders)
        {
            if (collider.CompareTag("Block"))
            {
                PushBlock(collider.gameObject);
            }
        }
    }

    void PushBlock(GameObject block)
    {
        // Calculate push direction based on player's facing direction
        Vector3 pushDirection = transform.right; // Adjust as needed

        // Apply force to the block in the push direction
        block.GetComponent<Rigidbody2D>().AddForce(pushDirection * pushForce, ForceMode2D.Impulse);
    }

    // Draw the box in the scene view for debugging purposes
    void OnDrawGizmosSelected()
    {
        Gizmos.color = Color.red;
        Gizmos.DrawWireCube(transform.position, boxSize);
    }

    /// <summary>
    /// ////////////////////////////////////
    /// </summary>
    /// <param name="time"></param>
    /// <param name="animationName"></param>
    /// <returns></returns>
    // OLD INTERACT
    //////////////////////////////////////
    // Check if spacebar is pressed down
    // if (Input.GetKeyDown(KeyCode.Space))
    // {
    //     interactButtonHeld = true;
    //     interactHoldTimer = Time.time; // Record the time when spacebar is pressed down
    // }

    // // Check if spacebar is released
    // if (Input.GetKeyUp(KeyCode.Space))
    // {
    //     interactButtonHeld = false;
    // }

    // // Check if spacebar is held down for one second
    // if (interactButtonHeld)
    // {
    //     // Animating circle
    //     InteractCircle.GetComponent<InteractCircleController>().fillAmount = Mathf.Clamp01(Time.time - interactHoldTimer);
    //     if(Time.time - interactHoldTimer >= interactHoldTimeAmount)
    //     {
    //         Debug.Log("Spacebar held for one second");
    //         // Perform actions when spacebar is held for one second
    //     }
    // }
    // else InteractCircle.GetComponent<InteractCircleController>().fillAmount = 0;

    // StartCoroutine(InteractCircle.GetComponent<InteractCircleController>().playButtonPressAnimation());

        

    IEnumerator ChangeAnimationWithDelay(float time, string animationName)
    {
        // Wait for time seconds
        yield return new WaitForSeconds(time);

        Debug.Log("Co-routine resumed after " + time + " seconds.");

        // Start Idle animation
        animator.Play(animationName);
    }

    IEnumerator ToggleControls(float time)
    {
        // Wait for time seconds
        yield return new WaitForSeconds(time);

        Debug.Log("Co-routine resumed after " + time + " seconds.");

        controlEnabled = !controlEnabled;
    }

}
