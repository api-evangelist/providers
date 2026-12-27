---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Activities API from Hang — 2 operation(s) for activities.
  name: Hang Activities API
  phrasing_intents:
  - id: post_v2_program-memberships_program_membership_id_activities
    intent: Record a loyalty activity for a member
    question: How do I record a transaction or reward for a loyalty member?
  - id: post_v2_program-memberships_program_membership_id_activies_synchronous
    intent: Record a point activity for a member synchronously
    question: How do I add a point earning activity to a program member in real time?
  phrasing_ops: 2
  slug: hang-activities-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Loot Box Reward Choices API from Hang — 2 operation(s) for loot box reward choices.
  name: Hang Loot Box Reward Choices API
  phrasing_intents:
  - id: post_v2_admin_loot_box_reward_choices
    intent: Create a loot box reward choice
    question: How do I add a new reward choice to a loot box?
  - id: patch_v2_admin_loot_box_reward_choices_loot_box_reward_choice_id
    intent: Update a loot box reward choice
    question: Can I change the point value of a loot box reward choice?
  phrasing_ops: 2
  slug: hang-loot-box-reward-choices-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Loot box reward probabilities API from Hang — 2 operation(s) for loot box reward probabilities.
  name: Hang Loot box reward probabilities API
  phrasing_intents:
  - id: post_v2_admin_loot_box_reward_probabilities
    intent: Create a loot box reward probability
    question: How do I set the chance a player gets a specific reward from a loot box?
  - id: patch_v2_admin_loot_box_reward_probabilities_loot_box_reward_probability_id
    intent: Update a loot box reward probability
    question: How do I change the chance a loot box reward is drawn?
  - id: delete_v2_admin_loot_box_reward_probabilities_loot_box_reward_probability_id
    intent: Delete a loot box reward probability
    question: How do I remove a reward choice from a loot box by its probability ID?
  phrasing_ops: 3
  slug: hang-loot-box-reward-probabilities-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Loot Boxes API from Hang — 4 operation(s) for loot boxes.
  name: Hang Loot Boxes API
  phrasing_intents:
  - id: get_v2_admin_loot-boxes
    intent: List loot boxes in a loyalty program
    question: What loot boxes are set up in my loyalty program?
  - id: post_v2_admin_loot-boxes
    intent: Create a loot box
    question: How do I add a new loot box to my loyalty program?
  - id: get_v2_admin_loot-boxes_loot_box_id
    intent: Get a loot box
    question: What are the details of one loot box?
  - id: patch_v2_admin_loot-boxes_loot_box_id
    intent: Update a loot box
    question: How do I change the name or description of a loot box?
  - id: get_v2_program-memberships_program_membership_id_loot-boxes
    intent: List a member's loot boxes
    question: Which loot boxes has a loyalty member earned?
  - id: post_v2_program-memberships_program_membership_id_loot-boxes_loot_box_id_open
    intent: Open a loot box
    question: How does a member open a loot box?
  phrasing_ops: 6
  slug: hang-loot-boxes-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Member Actions API from Hang — 3 operation(s) for member actions.
  name: Hang Member Actions API
  phrasing_intents:
  - id: post_v2_admin_program-memberships_program_membership_id_member-actions_grant-reward
    intent: Grant an NFT reward to a member
    question: How do I give a member a specific NFT reward?
  - id: post_v2_admin_program-memberships_program_membership_id_member-actions_grant-loot-box
    intent: Grant a loot box to a member
    question: How do I give a member a loot box?
  - id: post_v2_admin_program-memberships_program_membership_id_member-actions_grant-points
    intent: Grant points to a member
    question: How do I add loyalty points to a member?
  - id: post_v2_admin_program-memberships_program_membership_id_member-actions_activity
    intent: Record a member activity
    question: How do I record a member's activity like a purchase?
  phrasing_ops: 4
  slug: hang-member-actions-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Memberships API from Hang — 10 operation(s) for memberships.
  name: Hang Memberships API
  phrasing_intents:
  - id: post_v2_program-memberships
    intent: Add a family member to a loyalty program
    question: How do I add a child to my loyalty program by birthday?
  - id: post_membership_program_membership_id_social-media-credentials
    intent: Set a member's social media handles
    question: How do I link a member's Twitter handle to their loyalty membership?
  - id: get_membership_program_membership_id
    intent: Get a membership with its social media credentials
    question: What social media handles are linked to a loyalty membership?
  - id: get_membership_wallets_wallet_address
    intent: Find a membership by wallet address
    question: Which loyalty member owns a given wallet address?
  - id: post_v2_program-memberships_program_membership_id_add-trait
    intent: Add a trait to a membership
    question: How do I tag a loyalty member with a trait like 'VIP'?
  - id: post_v2_program-memberships_program_membership_id_remove-trait
    intent: Remove a trait from a membership
    question: How do I remove a trait from a loyalty member?
  - id: post_v2_program-memberships_program_membership_id_set-image
    intent: Set a membership's profile image
    question: How do I upload a photo for a loyalty member?
  - id: patch_v2_program-memberships_program_membership_id
    intent: Update a membership's wallet or external ID
    question: How do I link an existing membership to a wallet address?
  phrasing_ops: 10
  slug: hang-memberships-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Program memberships API from Hang — 3 operation(s) for program memberships.
  name: Hang Program memberships API
  phrasing_intents:
  - id: get_v2_admin_program-memberships
    intent: List loyalty program members
    question: Which users are enrolled in our loyalty program?
  - id: get_v2_admin_program-memberships_program_membership_id
    intent: Get a program membership
    question: What user data is stored for one loyalty member?
  - id: patch_v2_admin_program_memberships_program_membership_id
    intent: Update a program membership
    question: Can I change a loyalty member's Instagram or TikTok handle?
  - id: get_v2_admin_program-memberships_program_membership_id_bonus-rewards
    intent: List a member's bonus rewards
    question: What bonus rewards has a loyalty member earned?
  - id: get_v2_admin_program-memberships_program_membership_id_program-and-tier-rewards
    intent: List a member's option rewards
    question: Which option rewards are available to a loyalty member?
  - id: get_v2_admin_program-memberships_program_membership_id_activity-history
    intent: Get a member's activity history
    question: What has a loyalty member done in the program over time?
  - id: get_v2_admin_program-memberships_program_membership_id_quest-activities
    intent: Get a member's quest history
    question: Which quests has a loyalty member completed?
  phrasing_ops: 7
  slug: hang-program-memberships-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Program Tiers API from Hang — 1 operation(s) for program tiers.
  name: Hang Program Tiers API
  phrasing_intents:
  - id: get_v2_admin_program-tiers
    intent: List loyalty program tiers
    question: What tier levels exist in a loyalty program?
  phrasing_ops: 1
  slug: hang-program-tiers-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The ProgramMembershipPuzzles API from Hang — 3 operation(s) for programmembershippuzzles.
  name: Hang ProgramMembershipPuzzles API
  phrasing_intents:
  - id: get_v2_program-memberships_program_membership_id_puzzles
    intent: List a member's program puzzles
    question: Which puzzles has a loyalty member solved so far?
  - id: get_v2_program-memberships_program_membership_id_puzzles_puzzle_id
    intent: Get one puzzle for a member
    question: What are the details of a specific puzzle a member owns?
  - id: post_v2_program-memberships_program_membership_id_puzzles_puzzle_id_complete
    intent: Mark a member's puzzle as complete
    question: How does a member redeem a completed puzzle?
  phrasing_ops: 3
  slug: hang-programmembershippuzzles-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Programs API from Hang — 2 operation(s) for programs.
  name: Hang Programs API
  phrasing_intents:
  - id: get_programs_tiers
    intent: List loyalty program tiers and benefits
    question: What tier levels and benefits exist in the loyalty program?
  - id: get_v2_admin_program
    intent: Get the current program's details
    question: What program details does the current JWT belong to?
  phrasing_ops: 2
  slug: hang-programs-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Puzzles API from Hang — 4 operation(s) for puzzles.
  name: Hang Puzzles API
  phrasing_intents:
  - id: post_v2_admin_puzzle-pieces
    intent: Add a piece to a puzzle
    question: How do I add a new piece to a puzzle?
  - id: patch_v2_admin_puzzle-pieces_puzzle_piece_id
    intent: Update a puzzle piece
    question: Can I move an existing puzzle piece to another slot?
  - id: get_v2_admin_puzzles_puzzle_id
    intent: Get a puzzle
    question: What rewards and loot boxes are on a particular puzzle?
  - id: patch_v2_admin_puzzles_puzzle_id
    intent: Update a puzzle
    question: Can I change the image or description of a puzzle?
  - id: post_v2_admin_puzzles
    intent: Create a puzzle
    question: How do I create a new puzzle for my loyalty program?
  phrasing_ops: 5
  slug: hang-puzzles-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Quests API from Hang — 9 operation(s) for quests.
  name: Hang Quests API
  phrasing_intents:
  - id: get_v2_program-memberships_program_membership_id_quests_opt-ins
    intent: List a member's quest opt-ins
    question: Which quests has a program member opted into?
  - id: get_v2_admin_quests
    intent: List all quests
    question: What quests are available in the loyalty program?
  - id: post_v2_admin_quests
    intent: Create a quest
    question: How do I create a new loyalty quest?
  - id: post_v2_program-memberships_program_membership_id_quests_quest_id_opt-in
    intent: Opt a member into a quest
    question: How does a user opt into a quest?
  - id: post_opt-ins_opt_in_id_claim-quest-prize
    intent: Claim a quest's prize
    question: How do I claim the prize a user earned by completing a quest?
  - id: post_opt-ins_opt_in_id_claim-activity-prize
    intent: Claim an activity's prize
    question: How do I claim the prize for one activity within a quest?
  - id: post_v2_admin_quests_quest_id_quest-requirements
    intent: Add a requirement to a quest
    question: How do I add a new activity threshold requirement to a quest?
  - id: get_v2_admin_quests_quest_id
    intent: Get a quest
    question: What are the requirements and dates of one quest?
  phrasing_ops: 11
  slug: hang-quests-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Redemptions API from Hang — 4 operation(s) for redemptions.
  name: Hang Redemptions API
  phrasing_intents:
  - id: get_wallets_wallet_address_redemptions
    intent: List redemptions for a wallet
    question: Which rewards has a particular wallet address redeemed?
  - id: post_wallets_wallet_address_redemptions
    intent: Generate a redemption code for a wallet
    question: How do I issue a redemption code for a reward to a wallet?
  - id: post_redemptions_redemption_uuid_redeem
    intent: Redeem a redemption code (legacy)
    question: How do I redeem a redemption code with the older v1 endpoint?
  - id: get_v2_program-memberships_program_membership_id_redemptions
    intent: List redemptions for a program membership
    question: What has a program membership redeemed?
  - id: post_v2_program-memberships_program_membership_id_redemptions
    intent: Generate a redemption code for a program membership
    question: How do I issue a redemption code for a program membership?
  - id: post_v2_redemptions_redemption_uuid_redeem
    intent: Redeem a redemption code
    question: How do I redeem a redemption code by its UUID?
  phrasing_ops: 6
  slug: hang-redemptions-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Rewards API from Hang — 5 operation(s) for rewards.
  name: Hang Rewards API
  phrasing_intents:
  - id: get_v2_program-memberships_program_membership_id_rewards
    intent: List rewards for a program membership
    question: Which rewards are available to a particular program membership?
  - id: get_v2_admin_rewards_reward_uuid
    intent: Get a reward by its ID
    question: How do I look up one reward by its unique ID?
  - id: patch_v2_admin_rewards_reward_uuid
    intent: Update a reward
    question: Can I change the terms or expiry of an existing reward?
  - id: post_v2_admin_rewards
    intent: Create a reward
    question: How do I create a new reward for my loyalty program?
  - id: post_v2_admin_rewards_batch-create
    intent: Create many rewards at once
    question: Can I add a whole list of rewards in one request?
  - id: patch_v2_admin_rewards_batch-update
    intent: Edit or delete several rewards at once
    question: Can I update a batch of rewards and delete some in the same call?
  phrasing_ops: 6
  slug: hang-rewards-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The TokenizedRewards API from Hang — 2 operation(s) for tokenizedrewards.
  name: Hang TokenizedRewards API
  phrasing_intents:
  - id: get_tokenized-rewards_contracts_contract_address_wallets_wallet_address
    intent: Get tokenized rewards balances for a wallet
    question: How much tokenized reward balance does a wallet hold?
  - id: post_tokenized-rewards_burn
    intent: Burn a tokenized reward
    question: How do I redeem a tokenized reward by burning it?
  phrasing_ops: 2
  slug: hang-tokenizedrewards-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Tokens API from Hang — 7 operation(s) for tokens.
  name: Hang Tokens API
  phrasing_intents:
  - id: get_wallets_wallet_address_tokens
    intent: List a wallet's token IDs
    question: Which token IDs belong to a given wallet address?
  - id: post_tokens_token_id_add-trait
    intent: Add a trait to a token
    question: How do I give a token a trait like 'rare' or 'legendary'?
  - id: post_tokens_token_id_remove-trait
    intent: Remove a trait from a token
    question: How do I take a trait off a token?
  - id: post_tokens_token_id_set-token-image
    intent: Set a token's image
    question: How do I change the image shown on a token?
  - id: get_tokens_token_id_level
    intent: Get a token's tier and earned points
    question: What tier and earned points does a token have?
  - id: get_tokens_token_id_loot-boxes
    intent: List a token's loot boxes
    question: Which loot boxes are attached to a token?
  - id: posttokens_token_id_loot-boxes_loot_box_id_open
    intent: Open a loot box on a token
    question: How do I open a loot box on a token?
  phrasing_ops: 7
  slug: hang-tokens-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Users API from Hang — 1 operation(s) for users.
  name: Hang Users API
  phrasing_intents:
  - id: post_users
    intent: Add a new user to the loyalty program
    question: How do I add a new user to my loyalty program?
  phrasing_ops: 1
  slug: hang-users-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Wallet Integration API from Hang — 2 operation(s) for wallet integration.
  name: Hang Wallet Integration API
  phrasing_intents:
  - id: post_integrations_search
    intent: Look up a wallet or email integration
    question: Which email is linked to a given wallet address?
  - id: post_integrations
    intent: Link an email to a wallet address
    question: How do I link a customer's email to their wallet address?
  phrasing_ops: 2
  slug: hang-wallet-integration-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The ApplicableRewards API from Hang — 1 operation(s) for applicablerewards.
  name: Hang Applicable Rewards API
  phrasing_intents:
  - id: post_v2_program-memberships_program_membership_id_applicable-rewards
    intent: Get rewards applicable to a membership
    question: Which rewards apply to a program member's cart?
  phrasing_ops: 1
  slug: hang-applicablerewards-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The BalanceCards API from Hang — 4 operation(s) for balancecards.
  name: Hang Balance Cards API
  phrasing_intents:
  - id: get_v2_program-memberships_program_membership_id_balance-cards
    intent: List a program membership's balance cards
    question: Which balance cards belong to a loyalty program membership?
  - id: post_v2_program-memberships_program_membership_id_balance-cards
    intent: Create a balance card for a program membership
    question: How do I issue a new balance card to a loyalty member?
  - id: get_v2_program-memberships_program_membership_id_balance-cards_balance_card_id
    intent: Get one balance card
    question: What is the balance on a specific card?
  - id: post_v2_program-memberships_program_membership_id_balance-cards_deposit
    intent: Deposit money into a balance card
    question: How do I top up a loyalty member's balance card?
  - id: post_v2_program-memberships_program_membership_id_balance-cards_reverse-transaction
    intent: Reverse a balance transaction
    question: How do I reverse a transaction on a loyalty member's balance card?
  phrasing_ops: 5
  slug: hang-balancecards-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Bingo API from Hang — 2 operation(s) for bingo.
  name: Hang Bingo API
  phrasing_intents:
  - id: get_v2_admin_bingo-games
    intent: List bingo games and their tasks
    question: Which bingo games are set up and what tasks do they have?
  - id: post_v2_admin_bingo-games
    intent: Create a bingo game
    question: How do I create a bingo game with prizes?
  - id: get_v2_admin_bingo-games_bingo_game_id
    intent: Get a bingo game
    question: What prizes and tasks are in a particular bingo game?
  - id: patch_v2_admin_bingo-games_bingo_game_id
    intent: Update a bingo game
    question: Can I rename a bingo game or change its prizes?
  phrasing_ops: 4
  slug: hang-bingo-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Bingo Task API from Hang — 2 operation(s) for bingo task.
  name: Hang Bingo Task API
  phrasing_intents:
  - id: post_v2_admin_bingo-games_bingo_game_id_bingo-tasks
    intent: Create bingo tasks for a game
    question: How do I add a batch of bingo tasks to a game?
  - id: put_v2_admin_bingo-games_bingo_game_id_bingo-tasks_bulk-update
    intent: Update bingo tasks for a game
    question: How do I edit several bingo tasks on a bingo game?
  phrasing_ops: 2
  slug: hang-bingo-task-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Challenges API from Hang — 5 operation(s) for challenges.
  name: Hang Challenges API
  phrasing_intents:
  - id: get_v2_admin_challenges
    intent: List loyalty challenges
    question: What challenges are set up for my loyalty program?
  - id: post_v2_admin_challenges
    intent: Create a loyalty challenge
    question: How do I create a new challenge that rewards points for completing a streak?
  - id: post_v2_admin_challenges_challenge_id_update-status
    intent: Update a challenge's status
    question: How do I activate or deactivate a challenge?
  - id: patch_v2_admin_challenges_challenge_id
    intent: Update a challenge
    question: Can I change the activity types or intervals required on an existing challenge?
  - id: get_v2_admin_challenges_streak-config-info
    intent: Get streak challenge config
    question: What interval and completion settings does a streak challenge use?
  - id: get_v2_admin_challenges_settings-config-info
    intent: Get challenge settings config
    question: What settings govern how challenges are created and run?
  phrasing_ops: 6
  slug: hang-challenges-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Integrations API from Hang — 3 operation(s) for integrations.
  name: Hang Integrations API
  phrasing_intents:
  - id: get_v2_admin_integrations
    intent: Get the state of program integrations
    question: Which integrations are connected to my loyalty program?
  - id: get_v2_admin_integrations_square
    intent: Get the Square app install URL
    question: How do I install the Square app for my loyalty program?
  - id: post_v2_admin_integrations_square_disconnect
    intent: Disconnect the Square integration
    question: How do I disconnect the Square app from my program?
  phrasing_ops: 3
  slug: hang-integrations-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Orders API from Hang — 1 operation(s) for orders.
  name: Hang Orders API
  phrasing_intents:
  - id: post_v2_external_orders
    intent: Import an order from an external system
    question: Can I push an order from my own POS into Hang?
  phrasing_ops: 1
  slug: hang-orders-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Program Segments API from Hang — 4 operation(s) for program segments.
  name: Hang Program Segments API
  phrasing_intents:
  - id: get_v2_admin_program-segments
    intent: List program segments
    question: What program segments exist in my loyalty program?
  - id: post_v2_admin_program-segments
    intent: Create a program segment
    question: How do I add a new segment to a loyalty program?
  - id: get_v2_admin_program-memberships_program_membership_id_program-segments
    intent: List segments a member belongs to
    question: Which program segments does a particular member belong to?
  - id: get_v2_admin_program-segments_id
    intent: Get a program segment
    question: What are the details of one program segment?
  - id: delete_v2_admin_program-segments_id
    intent: Delete a program segment
    question: How do I remove a segment from a program?
  - id: get_v2_admin_program-segments_id_members
    intent: List members of a program segment
    question: Who are the members of a particular program segment?
  phrasing_ops: 6
  slug: hang-program-segments-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The Program stripe accounts API from Hang — 2 operation(s) for program stripe accounts.
  name: Hang Program stripe accounts API
  phrasing_intents:
  - id: get_v2_admin_program_stripe_accounts
    intent: Get a program's Stripe account
    question: Which Stripe account is linked to my loyalty program?
  - id: post_v2_admin_program_stripe_accounts_create
    intent: Link a Stripe account to a program
    question: How do I connect a Stripe account to a loyalty program?
  phrasing_ops: 2
  slug: hang-program-stripe-accounts-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The promotions API from Hang — 2 operation(s) for promotions.
  name: Hang Promotions API
  phrasing_intents:
  - id: get_v2_admin_promotions
    intent: List a loyalty program's promotions
    question: Which promotions are currently running in my loyalty program?
  - id: post_v2_admin_promotions
    intent: Create a promotion
    question: How do I add a new promotion to my loyalty program?
  - id: patch_v2_admin_promotions_promotion_id
    intent: Update a promotion
    question: Can I change the end date of an existing promotion?
  phrasing_ops: 3
  slug: hang-promotions-api
- baseURL: https://loyalty.hang.xyz/partner-api
  baseurl_source: declared
  description: The ToastTakeoutOrders API from Hang — 3 operation(s) for toasttakeoutorders.
  name: Hang Toast Takeout Orders API
  phrasing_intents:
  - id: get_v2_admin_toast_takeout_orders
    intent: List a program member's Toast takeout orders
    question: How do I see all the Toast takeout orders for a loyalty program member?
  - id: get_v2_admin_toast_takeout_orders_reference
    intent: Get a program member's Toast takeout order
    question: What did a specific program member order from Toast takeout?
  - id: post_v2_admin_toast_takeout_orders_reference_refund
    intent: Refund a program member's Toast takeout order
    question: How do I refund a program member's paid Toast takeout order?
  phrasing_ops: 3
  slug: hang-toasttakeoutorders-api
artifact_total: 58
asyncapis:
- description: ''
  name: Hang Webhooks
  slug: hang-webhooks
collections:
- collection_type: open
  name: Hang Partner API (params in:formData) Activities API
  slug: open-hang-activities-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Loot Box Reward Choices API
  slug: open-hang-loot-box-reward-choices-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Loot box reward probabilities API
  slug: open-hang-loot-box-reward-probabilities-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Loot Boxes API
  slug: open-hang-loot-boxes-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Member Actions API
  slug: open-hang-member-actions-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Memberships API
  slug: open-hang-memberships-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Program memberships API
  slug: open-hang-program-memberships-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Program Tiers API
  slug: open-hang-program-tiers-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities ProgramMembershipPuzzles API
  slug: open-hang-programmembershippuzzles-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Programs API
  slug: open-hang-programs-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Puzzles API
  slug: open-hang-puzzles-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Quests API
  slug: open-hang-quests-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Redemptions API
  slug: open-hang-redemptions-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Rewards API
  slug: open-hang-rewards-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities TokenizedRewards API
  slug: open-hang-tokenizedrewards-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Tokens API
  slug: open-hang-tokens-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Users API
  slug: open-hang-users-api
- collection_type: open
  name: Hang Partner API (params in:formData) Activities Wallet Integration API
  slug: open-hang-wallet-integration-api
common:
- group: commercial
  href: https://artifacts.apis.io/hang/plans/hang-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hang-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hang/capabilities/hang-capability-edges.yml
  title: Hang Business Capability Map
  type: CapabilityMap
  url: capabilities/hang-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/hang/security/hang-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hang-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hang/security/hang-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hang-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hang/security/hang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hang-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hang/authentication/hang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hang-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hang.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hang.com/hang-platform
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hang.com/hang-platform
- group: docs
  title: ''
  type: APIReference
  url: https://app.swaggerhub.com/apis/Hang.xyz/hang_partner_api/2023.09.07
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hang.com/hang-platform/api-usage/creating-program-memberships-for-new-users
- group: build
  title: ''
  type: Integrations
  url: https://www.hang.com/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hang.com
- group: start
  title: ''
  type: SignUp
  url: https://copilot.hang.com/login
- group: start
  title: ''
  type: Login
  url: https://copilot.hang.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hang.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hang.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hang.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.hang.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.hang.com/security
- group: agent
  href: https://artifacts.apis.io/hang/llms/hang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hang-llms.txt
- group: agent
  href: https://artifacts.apis.io/hang/mcp/hang-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hang-mcp.yml
- group: design
  href: https://artifacts.apis.io/hang/errors/hang-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hang-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hang/conventions/hang-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hang-conventions.yml
- group: design
  href: https://artifacts.apis.io/hang/conventions/hang-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hang-conventions.yml
- group: design
  href: https://artifacts.apis.io/hang/lifecycle/hang-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hang-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hang/conformance/hang-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hang-conformance.yml
- group: design
  href: https://artifacts.apis.io/hang/data-model/hang-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hang-data-model.yml
- group: design
  href: https://artifacts.apis.io/hang/asyncapi/hang-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hang-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hang/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hang/overlays/hang-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hang-partner-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/hang/terms/hang-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hang-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hang/privacy/hang-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hang-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hang/compliance/hang-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hang-compliance.yml
- group: other
  href: https://artifacts.apis.io/hang/eligibility/hang-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hang-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hang/ai-preferences/hang-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hang-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hang/data-license/hang-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hang-data-license.yml
created: '2026-07-17'
description: Hang is a customer loyalty and engagement platform (originally a Paradigm-backed Web3 brand-loyalty company, now positioned as an AI-driven "autonomous marketing system") used by restaurant, beauty, apparel, and e-commerce brands to build and run tier-based membership and rewards programs. Its Partner API powers program memberships, points and activities, quests, challenges, puzzles, loot/mystery boxes, rewards and redemptions, balance/gift cards, tokenized rewards, program tiers and segments, plus point-of-sale integrations with Toast and Square and real-time webhooks. Brands can embed a white-labeled rewards portal or drive the whole loyalty experience programmatically through the REST API.
finops:
- has_sources: true
  method: derived
  name: Hang Finops
  primary_unit: ''
  service_category: ''
  slug: hang-finops
  template: true
image: https://hang.com/og-image.png
layout: provider
modified: '2026-07-19'
name: Hang
nav: Providers
network: true
overview: 'Hang publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Activities API, Loot Box Reward Choices API, Loot box reward probabilities API, and 26 more. Tagged areas include Company, Consumer, Loyalty, Rewards, and Membership.


  The Hang catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hang''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 31 more developer resources.'
plans:
- name: Hang Plans Pricing
  plan_count: 0
  slug: hang-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Hang API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 3
  slug: hang-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 49.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 53.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hang/hang-2026-07-25T220618.png
security:
- kind: authentication
  name: Hang Authentication
  slug: hang-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hang Domain Security
  slug: hang-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hang Vulnerability Disclosure
  slug: hang-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Hang Trust Center
  slug: hang-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Enroll a member and record a point-earning activity
  slug: hang-enroll-and-record-activity
  url: https://artifacts.apis.io/hang/skills/hang-enroll-and-record-activity.md
- name: Redeem a reward for a member
  slug: hang-redeem-reward
  url: https://artifacts.apis.io/hang/skills/hang-redeem-reward.md
- name: Opt a member into a quest and claim the prize
  slug: hang-run-quest
  url: https://artifacts.apis.io/hang/skills/hang-run-quest.md
slug: hang
tags:
- Company
- Consumer
- Loyalty
- Rewards
- Membership
- Customer Engagement
- Marketing
- Restaurant
- Point-of-Sale
- Webhook
- Loyalty & Incentives
website: https://www.hang.com
---
