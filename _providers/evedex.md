---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 282
  human_in_the_loop: 11
  name: EVEDEX Agentic Access
  operation_count: 551
  slug: evedex-agentic-access
  summary_line: 551 operations · 282 acting · 11 human-in-the-loop
api_count: 11
apis:
- description: The GitBook developer portal and agent-native documentation surface. Every page is retrievable as markdown by appending .md, llms.txt indexes the full corpus, and GitBook exposes an ask= query paramet
  name: EVEDEX Documentation & Agent Surface
  slug: evedex-documentation-agent-surface
- description: Real-time exchange events over WebSocket, brokered by Centrifugo with JWT channel access rights and epoch-based state recovery. Seventeen documented channels cover heartbeat, matcher state, instrument
  name: EVEDEX Async API (Centrifugo)
  slug: evedex-async-api-centrifugo
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The ACL API from EVEDEX — 3 operation(s) for acl.
  name: EVEDEX ACL API
  phrasing_intents:
  - id: deleteAuthRoleByUserId
    intent: Remove a user's auth role
    question: How do I revoke a role from a user?
  - id: getAuthRoleByUserId
    intent: Get a user's auth role
    question: What role is assigned to a particular user?
  - id: postAuthRoleByUserId
    intent: Assign an auth role to a user
    question: How do I assign a role to a user?
  - id: getAuthRole
    intent: List all auth roles
    question: Which roles exist in the auth system?
  - id: postAuthRoleMeElevate
    intent: Elevate my own role with 2FA
    question: How do I elevate my own role using two-factor authentication?
  phrasing_ops: 5
  slug: evedex-acl-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 3
  description: The AI Strategy API from EVEDEX — 5 operation(s) for ai strategy.
  name: EVEDEX AI Strategy API
  phrasing_intents:
  - id: putApiAiStrategy
    intent: Replace the AI strategy
    question: How do I overwrite the existing AI strategy with a new one?
  - id: deleteApiAiStrategy
    intent: Delete the AI strategy
    question: How do I remove an AI strategy?
  - id: getApiAiStrategy
    intent: Get the trading strategy configuration
    question: What initial deposit and settings does our AI strategy use?
  - id: postApiAiStrategy
    intent: Create an AI strategy
    question: How do I set up a new AI strategy with an exchange API key?
  - id: getApiAiStrategyPairs
    intent: List trading pairs for the AI strategy
    question: Which trading pairs can the AI strategy trade?
  - id: getApiAiStrategyBest
    intent: Find the best AI strategy
    question: What is the most profitable AI strategy?
  - id: getApiAiStrategyAll
    intent: List AI strategies with filters
    question: Can I see all AI strategies on a pair and timeframe?
  - id: getApiAiStrategyOrder
    intent: List orders placed by AI strategies
    question: What orders has my trading bot placed?
  phrasing_ops: 8
  slug: evedex-ai-strategy-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Aml API from EVEDEX — 3 operation(s) for aml.
  name: EVEDEX Aml API
  phrasing_intents:
  - id: postApiWithdrawUnblock
    intent: Unblock a blocked withdrawal
    question: How do I lift the block on a withdrawal that was flagged for AML?
  - id: postApiWithdrawReject
    intent: Reject a blocked withdrawal
    question: How do I reject a withdrawal that was blocked for AML?
  - id: getApiWithdrawBlockedList
    intent: List blocked withdrawals
    question: Which withdrawals are blocked for AML?
  phrasing_ops: 3
  slug: evedex-aml-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Article API from EVEDEX — 2 operation(s) for article.
  name: EVEDEX Article API
  phrasing_intents:
  - id: getApiArticle
    intent: List API documentation articles
    question: What API documentation articles are available?
  - id: getApiArticleByArticleId
    intent: Get one API documentation article
    question: How do I read a single API article by its ID?
  phrasing_ops: 2
  slug: evedex-article-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Auth API from EVEDEX — 11 operation(s) for auth.
  name: EVEDEX Auth API
  phrasing_intents:
  - id: postAuthVerifyMessage
    intent: Verify a signed message for auth
    question: How do I prove my wallet owns an account by signing a message?
  - id: postAuthSignInBy
    intent: Sign in to auth by user ID
    question: How do I sign in to the auth service for a specific user?
  - id: postAuthRevoke
    intent: Revoke the current auth session
    question: How do I log out of the current auth session?
  - id: postAuthRefresh
    intent: Refresh the current auth session
    question: How do I get a fresh auth token without signing in again?
  - id: getAuthNonce
    intent: Get a fresh auth nonce
    question: What nonce do I need to sign before logging in?
  - id: putAuthRefreshByIdDisable
    intent: Disable one refresh token
    question: How do I invalidate a single refresh token?
  - id: putAuthRefreshByIdDisableAll
    intent: Disable all refresh tokens for a user
    question: How do I invalidate every refresh token a user has?
  - id: getApiAuthUserList
    intent: List authenticated users
    question: Which users are authenticated on this exchange?
  phrasing_ops: 11
  slug: evedex-auth-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: contract
  description: The Badge API from EVEDEX — 10 operation(s) for badge.
  name: EVEDEX Badge API
  phrasing_intents:
  - id: getApiBadgeList
    intent: List badge templates
    question: What badge templates are available for sharing?
  - id: postApiPositionHistoryByPositionIdShare
    intent: Share a position history as a badge
    question: How do I share a user's position history as a badge?
  - id: getApiPositionHistoryByPositionHistoryIdShareByCode
    intent: Get a shared position history badge
    question: Can I open a shared badge of a user's position history?
  - id: getApiPositionByPositionIdShareByCode
    intent: Get a shareable position badge link
    question: Can I get a shareable badge for a position by its id and code?
  - id: postApiPointsShare
    intent: Share a user's points as a badge
    question: How do I share a user's points as a badge?
  - id: getApiPointsShareByCode
    intent: Get a shared points badge
    question: Can I open a shared badge of a user's points?
  - id: getApiOrderSharedByPageId
    intent: Get a shared order page
    question: Can I open a shared order page?
  - id: postApiOrderByOrderIdShare
    intent: Share an order as a badge
    question: How do I share an order as a badge?
  phrasing_ops: 10
  slug: evedex-badge-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Bill API from EVEDEX — 5 operation(s) for bill.
  name: EVEDEX Bill API
  phrasing_intents:
  - id: postAuthUserBillByIdPayment
    intent: Pay a user's bill
    question: How do I pay a bill for a logged-in user?
  - id: getAuthUserBillList
    intent: List a user's bills
    question: Which bills does the logged-in user have?
  - id: getAuthUserBill
    intent: Get a user's bill for a product
    question: What does a logged-in user owe for a particular product?
  - id: getApiBillByBillId
    intent: Get a bill by its ID
    question: How do I fetch a bill when I only have its ID?
  - id: postApiBill
    intent: Create a bill for a user
    question: How do I create a bill for a user?
  phrasing_ops: 5
  slug: evedex-bill-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Blocked API from EVEDEX — 3 operation(s) for blocked.
  name: EVEDEX Blocked API
  phrasing_intents:
  - id: postApiWithdrawUnblock
    intent: Unblock a withdrawal
    question: How do I lift the block on a withdrawal that was flagged?
  - id: postApiWithdrawReject
    intent: Reject a withdrawal
    question: Can I decline a withdrawal request that was blocked?
  - id: getApiWithdrawBlockedList
    intent: List blocked withdrawals
    question: Which withdrawals are currently blocked?
  phrasing_ops: 3
  slug: evedex-blocked-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Bot API from EVEDEX — 6 operation(s) for bot.
  name: EVEDEX Bot API
  phrasing_intents:
  - id: putApiBotResult
    intent: Replace an API bot result
    question: How do I overwrite the result an API bot sent?
  - id: putApiBotOrder
    intent: Replace an API bot order
    question: How do I overwrite an API bot's order?
  - id: putApiBot
    intent: Replace an API bot
    question: How do I overwrite an API bot's settings?
  - id: getApiBotList
    intent: List API bots
    question: Which API bots are configured on my account?
  - id: putApiBotMarketplaceBitsgap
    intent: Replace Bitsgap API bot marketplace
    question: How do I replace the Bitsgap API bot marketplace?
  - id: getApiBotMarketplace
    intent: List API bot marketplace bots
    question: Which API bots are available on the marketplace?
  phrasing_ops: 6
  slug: evedex-bot-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Cashback API from EVEDEX — 2 operation(s) for cashback.
  name: EVEDEX Cashback API
  phrasing_intents:
  - id: postApiCashbackWithdraw
    intent: Withdraw cashback
    question: How do I withdraw my accumulated cashback?
  - id: getApiCashback
    intent: Get my cashback balance
    question: How much cashback do I have?
  phrasing_ops: 2
  slug: evedex-cashback-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Centrifugo API from EVEDEX — 1 operation(s) for centrifugo.
  name: EVEDEX Centrifugo API
  phrasing_intents:
  - id: postAuthCentrifugoSubscribe
    intent: Subscribe a client to a Centrifugo channel
    question: How do I connect a client to a Centrifugo channel for real-time updates?
  phrasing_ops: 1
  slug: evedex-centrifugo-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Challenges API from EVEDEX — 10 operation(s) for challenges.
  name: EVEDEX Challenges API
  phrasing_intents:
  - id: postApiChallengesSyncTickets
    intent: Create tickets for API challenges sync
    question: How do I create sync tickets for API challenges?
  - id: getApiChallengesSummary
    intent: Get a summary of API challenges
    question: What does the API challenges summary show?
  - id: getApiChallengesStreakSummary
    intent: Get the API challenges streak summary
    question: What is my current streak on API challenges?
  - id: postApiChallengesStreakRestore
    intent: Restore an API challenges streak
    question: How do I restore a streak on API challenges?
  - id: postApiChallengesRestart
    intent: Restart API challenges
    question: How do I restart my API challenges?
  - id: postApiChallengesManualClaim
    intent: Manually claim an API challenge
    question: How do I claim an API challenge by wallet address?
  - id: postApiChallengesByUserIdIncrease
    intent: Increase API challenges for a user
    question: How do I increase a user's API challenges?
  - id: postApiChallengesByChallengeIdClaim
    intent: Claim an API challenge by ID
    question: How do I claim a specific API challenge?
  phrasing_ops: 10
  slug: evedex-challenges-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: declared
  description: The Checkout API from EVEDEX — 1 operation(s) for checkout.
  name: EVEDEX Checkout API
  phrasing_intents:
  - id: postApiCheckoutByBillId
    intent: Create a checkout for a bill
    question: How do I create a checkout for an invoice so the customer can pay it?
  phrasing_ops: 1
  slug: evedex-checkout-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Claim stop list API from EVEDEX — 1 operation(s) for claim stop list.
  name: EVEDEX Claim stop list API
  phrasing_intents:
  - id: deleteApiClaimStopList
    intent: Delete a claim stop list
    question: How do I remove a claim stop list?
  - id: postApiClaimStopList
    intent: Create a claim stop list
    question: How do I create a claim stop list for my game?
  phrasing_ops: 2
  slug: evedex-claim-stop-list-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Coin API from EVEDEX — 2 operation(s) for coin.
  name: EVEDEX Coin API
  phrasing_intents:
  - id: putApiPairByPairIdFavorite
    intent: Set a favorite trading pair
    question: How do I mark a trading pair as a favorite?
  - id: getApiCoin
    intent: List supported coins
    question: Which coins can I trade on the exchange?
  phrasing_ops: 2
  slug: evedex-coin-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Collectable API from EVEDEX — 5 operation(s) for collectable.
  name: EVEDEX Collectable API
  phrasing_intents:
  - id: getApiCollectable
    intent: List collectable cards
    question: What collectable cards exist in EVEDEX?
  - id: getApiCollectableLimit
    intent: Get the collectable card limit
    question: What is the maximum number of collectable cards I can hold?
  - id: postApiCollectableFlip
    intent: Flip a collectable card
    question: How do I flip a collectable card?
  - id: postApiCollectableByCardIdClaim
    intent: Claim a collectable card
    question: How do I claim a collectable card I found?
  - id: postApiCollectableByCardIdActivate
    intent: Activate a collectable card
    question: How do I activate a collectable card?
  phrasing_ops: 5
  slug: evedex-collectable-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Comment API from EVEDEX — 2 operation(s) for comment.
  name: EVEDEX Comment API
  phrasing_intents:
  - id: putApiCourseByCourseIdLessonByLessonIdCommentByCommentId
    intent: Replace a lesson comment
    question: How do I edit a student's comment on a lesson?
  - id: deleteApiCourseByCourseIdLessonByLessonIdCommentByCommentId
    intent: Delete a lesson comment
    question: How do I remove a student's comment from a lesson?
  - id: getApiCourseByCourseIdLessonByLessonIdComment
    intent: List comments on a lesson
    question: What comments have been posted on a lesson?
  - id: postApiCourseByCourseIdLessonByLessonIdComment
    intent: Post a comment on a lesson
    question: How do I post a comment on a lesson?
  phrasing_ops: 4
  slug: evedex-comment-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Competition Templates API from EVEDEX — 3 operation(s) for competition templates.
  name: EVEDEX Competition Templates API
  phrasing_intents:
  - id: putApiCompetitionTemplatesById
    intent: Update a competition template
    question: How do I change the scoring strategy of an existing competition template?
  - id: getApiCompetitionTemplatesById
    intent: Get a competition template
    question: How do I see the scoring and rewards of one competition template?
  - id: getApiCompetitionTemplatesList
    intent: List competition templates
    question: Which competition templates are available for partners to enter?
  - id: postApiCompetitionTemplates
    intent: Create a competition template
    question: How do I create a new competition template with rewards?
  phrasing_ops: 4
  slug: evedex-competition-templates-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Competitions API from EVEDEX — 8 operation(s) for competitions.
  name: EVEDEX Competitions API
  phrasing_intents:
  - id: putApiCompetitionsById
    intent: Update a template-based competition
    question: How do I change the rewards of a competition?
  - id: getApiCompetitionsById
    intent: Get a template-based competition
    question: What are the start and end times of a template-based competition?
  - id: getApiCompetitionsPublic
    intent: List template-based competitions
    question: Which template-based competitions are currently running?
  - id: getApiCompetitionsParticipation
    intent: List my competition participation
    question: Which competitions have I already joined?
  - id: postApiCompetitionsByIdParticipate
    intent: Join a competition
    question: How do I enter a competition?
  - id: getApiCompetitionsList
    intent: List template-based competitions
    question: Which EVEDEX template-based competitions are running?
  - id: getApiCompetitionsByIdLeaderboardMe
    intent: See my rank in a competition
    question: Where do I rank in a template-based competition?
  - id: getApiCompetitionsByIdLeaderboard
    intent: List a competition's leaderboard
    question: Who is leading a template-based competition?
  phrasing_ops: 9
  slug: evedex-competitions-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Course API from EVEDEX — 10 operation(s) for course.
  name: EVEDEX Course API
  phrasing_intents:
  - id: postApiCourseByCourseIdTagDetach
    intent: Detach tags from a course
    question: How do I remove tags from a course?
  - id: postApiCourseByCourseIdTag
    intent: Add tags to a course
    question: How do I tag a course with new keywords?
  - id: putApiCourseByCourseIdOpengraphByOpengraphId
    intent: Update a course OpenGraph record
    question: How do I change the OpenGraph value for a course locale?
  - id: deleteApiCourseByCourseIdOpengraphByOpengraphId
    intent: Delete a course OpenGraph record
    question: How do I delete an OpenGraph record from a course?
  - id: postApiCourseByCourseIdOpengraph
    intent: Add an OpenGraph record to a course
    question: How do I add an OpenGraph title and description for a course locale?
  - id: putApiCourseByCourseIdTranslationGroup
    intent: Replace a course's translation group
    question: How do I set which courses share a translation group?
  - id: putApiCourseByCourseId
    intent: Update a course
    question: How do I change a course's name, description or release date?
  - id: getApiCourseByCourseId
    intent: Get a course
    question: How do I fetch a course's details in a specific locale?
  phrasing_ops: 14
  slug: evedex-course-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The CuratorCourse API from EVEDEX — 2 operation(s) for curatorcourse.
  name: EVEDEX Curator Course API
  phrasing_intents:
  - id: getApiCourseByCourseIdCurator
    intent: Get a course's curator
    question: Who is the curator assigned to a course?
  - id: postApiCourseByCourseIdCurator
    intent: Assign a curator to a course
    question: How do I assign a curator to a course?
  - id: deleteApiCourseByCourseIdCuratorByCuratorId
    intent: Remove a curator from a course
    question: How do I remove a curator from a course?
  phrasing_ops: 3
  slug: evedex-curatorcourse-api
- baseURL: https://market-data-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DailyStatistics API from EVEDEX — 1 operation(s) for dailystatistics.
  name: EVEDEX Daily Statistics API
  phrasing_intents:
  - id: getApiDailyStatistics
    intent: Get daily API usage statistics
    question: How much has the API been used each day?
  phrasing_ops: 1
  slug: evedex-dailystatistics-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The DailyTask API from EVEDEX — 3 operation(s) for dailytask.
  name: EVEDEX Daily Task API
  phrasing_intents:
  - id: getApiDailyTaskSummary
    intent: Summarize daily tasks
    question: How do I get the daily task summary?
  - id: postApiDailyTaskChestByChestIdClaim
    intent: Claim a daily task chest
    question: How do I claim a daily task chest?
  - id: postApiDailyTaskByTaskIdClaim
    intent: Claim a daily task
    question: How do I claim a daily task I completed?
  phrasing_ops: 3
  slug: evedex-dailytask-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Deposit API from EVEDEX — 1 operation(s) for deposit.
  name: EVEDEX Deposit API
  phrasing_intents:
  - id: getApiDepositReferralInfo
    intent: Get deposit referral info
    question: What deposit referral information is available?
  phrasing_ops: 1
  slug: evedex-deposit-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Deposit Bonus API from EVEDEX — 4 operation(s) for deposit bonus.
  name: EVEDEX Deposit Bonus API
  phrasing_intents:
  - id: getApiDepositBonusTransfer
    intent: List deposit bonus transfers
    question: Which deposit bonus transfers has the exchange made?
  - id: getApiDepositBonusState
    intent: Get deposit bonus state
    question: Is the deposit bonus program active?
  - id: getApiDepositBonusRules
    intent: Get deposit bonus rules
    question: What are the rules for earning a deposit bonus?
  - id: getApiDepositBonusBalance
    intent: Get my deposit bonus balance
    question: How much deposit bonus money do I have?
  phrasing_ops: 4
  slug: evedex-deposit-bonus-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Dev API from EVEDEX — 10 operation(s) for dev.
  name: EVEDEX Dev API
  phrasing_intents:
  - id: postAuthDevPromoUser
    intent: Create a dev promo user
    question: How do I create a promo user for dev testing?
  - id: postApiDevTradingVolume
    intent: Create dev trading volume
    question: Can I create a dev trading volume record for testing?
  - id: postApiDevExp
    intent: Create dev experience points
    question: How do I give a dev user experience points?
  - id: postApiDevCompetition
    intent: Create a dev competition
    question: How do I create a dev competition?
  - id: postApiDevTelegramByBotIdSend
    intent: Send a dev Telegram message
    question: How do I send a test Telegram message from a bot?
  - id: postApiDevCentrifugo
    intent: Publish a dev Centrifugo message
    question: How do I publish a test message to a Centrifugo channel?
  - id: postApiDevReward
    intent: Give a dev reward
    question: How do I give a test user a reward?
  - id: getApiDevUser
    intent: Get a dev user by code
    question: How do I look up a dev user with a code?
  phrasing_ops: 10
  slug: evedex-dev-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Discord API from EVEDEX — 3 operation(s) for discord.
  name: EVEDEX Discord API
  phrasing_intents:
  - id: postAuthDiscordRevoke
    intent: Revoke a Discord login
    question: How do I log a user out of Discord on EVEDEX?
  - id: getAuthDiscordLink
    intent: Get a Discord login link
    question: How do I get a link to connect my Discord account?
  - id: getAuthDiscordCallback
    intent: Complete the Discord login callback
    question: What happens after a user connects Discord?
  phrasing_ops: 3
  slug: evedex-discord-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Distribution API from EVEDEX — 5 operation(s) for distribution.
  name: EVEDEX Distribution API
  phrasing_intents:
  - id: postApiNotificationSendEmailList
    intent: Send an email notification to a list
    question: How do I email a list of users a notification in a given locale?
  - id: postApiNotificationSend
    intent: Send a notification to a user
    question: How do I send a push or email notification to a specific user?
  - id: getApiNotification
    intent: List notifications for a user
    question: Which notifications have been sent to a user?
  - id: postApiMessageDistribution
    intent: Distribute a message to a device group
    question: How do I push a message to a group of devices?
  - id: putApiMessagePersistentById
    intent: Replace a persistent message
    question: How do I update a message that stays on a device?
  phrasing_ops: 5
  slug: evedex-distribution-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Event API from EVEDEX — 3 operation(s) for event.
  name: EVEDEX Event API
  phrasing_intents:
  - id: postApiEventBulk
    intent: Send several API events in one request
    question: Can I submit a batch of API events at once?
  - id: postApiEvent
    intent: Record an API event
    question: How do I record an API event with a code and weight?
  - id: postApiEventByEventIdCalc
    intent: Calculate an API event by event id
    question: Can I calculate an API event using its event id?
  phrasing_ops: 3
  slug: evedex-event-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Exchange API from EVEDEX — 5 operation(s) for exchange.
  name: EVEDEX Exchange API
  phrasing_intents:
  - id: postApiWithdrawUnblock
    intent: Unblock a withdrawal
    question: How do I lift the block on a withdrawal that was flagged?
  - id: postApiWithdrawReject
    intent: Reject a withdrawal
    question: How do I decline a withdrawal request?
  - id: getApiWithdrawBlockedList
    intent: List blocked withdrawals
    question: Which withdrawals are currently blocked?
  - id: putApiTariffUserByAuthId
    intent: Replace a user's tariff
    question: How do I overwrite a user's tariff plan?
  - id: postApiTariffUserByAuthId
    intent: Create a user tariff
    question: How do I set up a tariff plan for a user?
  - id: getApiExchangeLiquidationLevelsByPair
    intent: Get liquidation levels for a pair
    question: At what price would a position on a pair get liquidated?
  phrasing_ops: 6
  slug: evedex-exchange-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The External API from EVEDEX — 3 operation(s) for external.
  name: EVEDEX External API
  phrasing_intents:
  - id: getApiExternalBySystemV1Orderbook
    intent: Get an order book for a contract pair
    question: What are the buy and sell orders for a contract pair on a market?
  - id: getApiExternalBySystemV1ContractSpecs
    intent: Get contract specs for a pair
    question: What are the specs of a contract pair on a market?
  - id: getApiExternalBySystemV1Contracts
    intent: List contracts on a market
    question: Which contracts are trading on a market?
  phrasing_ops: 3
  slug: evedex-external-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The File API from EVEDEX — 10 operation(s) for file.
  name: EVEDEX File API
  phrasing_intents:
  - id: postApiFile
    intent: Upload a file to the API
    question: How do I upload a file through the API?
  - id: postApiFileGenerateUploadLink
    intent: Generate an upload link for a file
    question: How do I get a link to upload a file?
  - id: deleteApiFileByFileId
    intent: Delete a file by ID
    question: How do I delete a file from the API?
  - id: postApiFileApprove
    intent: Approve a file by ID and extension
    question: How do I approve a file that was uploaded?
  - id: postAuthFileGenerateUploadLink
    intent: Generate an upload link for an auth file
    question: How do I get a temporary upload link for a file in the authentication context?
  - id: postAuthFileApprove
    intent: Approve an auth file by ID and extension
    question: How do I approve an auth file?
  - id: postApiFiles
    intent: Upload several files at once
    question: How do I upload multiple files in one request?
  - id: getApiFilesList
    intent: List uploaded files
    question: Which files have been uploaded to the API?
  phrasing_ops: 10
  slug: evedex-file-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Funded Account API from EVEDEX — 3 operation(s) for funded account.
  name: EVEDEX Funded Account API
  phrasing_intents:
  - id: getApiFundedAccountUserList
    intent: List funded account users
    question: Which users have funded accounts on the exchange?
  - id: getApiFundedAccountList
    intent: List funded accounts
    question: What funded accounts exist on the exchange?
  - id: postApiFundedAccountCreate
    intent: Create a funded account
    question: How do I create a funded account for a user?
  phrasing_ops: 3
  slug: evedex-funded-account-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The GrandContest API from EVEDEX — 7 operation(s) for grandcontest.
  name: EVEDEX Grand Contest API
  phrasing_intents:
  - id: getApiGrandContestVolumeScale
    intent: See volume tiers and daily volume for a contest
    question: What are the volume tiers and how much volume has been traded today?
  - id: getApiGrandContestTopEarners
    intent: List the top 50 USDT earners
    question: Who are the top 50 users by USDT earned?
  - id: getApiGrandContestMe
    intent: Get my grand contest stats
    question: How am I doing in the grand contest?
  - id: getApiGrandContest
    intent: List all grand contest competitions
    question: Which grand contest competitions are running?
  - id: getApiGrandContestLeaderboard
    intent: See the top 250 volume traders
    question: Who are the top 250 traders by volume?
  - id: postApiGrandContestClaimMilestone
    intent: Claim the 100 USDT milestone reward
    question: How do I claim the 100 USDT milestone reward?
  - id: postApiGrandContestClaim
    intent: Claim available USDT rewards
    question: How do I claim my available USDT rewards?
  phrasing_ops: 7
  slug: evedex-grandcontest-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Hedging API from EVEDEX — 2 operation(s) for hedging.
  name: EVEDEX Hedging API
  phrasing_intents:
  - id: postApiHedgingFineryAccount
    intent: Create a Finery hedging account
    question: How do I connect my Finery account for hedging?
  - id: postApiHedgingBybitAccount
    intent: Create a Bybit hedging account
    question: Can I connect a Bybit account to hedging?
  phrasing_ops: 2
  slug: evedex-hedging-api
- baseURL: https://market-data-api.evedex.com
  baseurl_source: declared
  description: The History API from EVEDEX — 5 operation(s) for history.
  name: EVEDEX History API
  phrasing_intents:
  - id: getApiRemoveTaskList
    intent: List data removal tasks
    question: Which data removal tasks have been run on my history?
  - id: postApiHistoryByInstrumentRemove
    intent: Remove history for an instrument
    question: How do I delete historical data for one instrument?
  - id: getApiHistoryByInstrumentList
    intent: List an instrument's history
    question: What historical data is available for an instrument?
  - id: getApiImportTaskList
    intent: List data import tasks
    question: Which data import tasks have been run on my history?
  - id: postApiHistoryByInstrumentImport
    intent: Import history for an instrument
    question: How do I import historical data for an instrument?
  phrasing_ops: 5
  slug: evedex-history-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Homework API from EVEDEX — 2 operation(s) for homework.
  name: EVEDEX Homework API
  phrasing_intents:
  - id: getApiCourseByCourseIdLessonByLessonIdHomework
    intent: List a student's homework for a lesson
    question: What homework has a student submitted for a lesson?
  - id: postApiCourseByCourseIdLessonByLessonIdHomework
    intent: Submit homework for a lesson
    question: How do I submit my answers for a lesson to the course?
  - id: putApiCourseByCourseIdLessonByLessonIdHomeworkByHomeworkId
    intent: Grade a lesson's homework submission
    question: How do I grade a student's homework submission?
  - id: getApiCourseByCourseIdLessonByLessonIdHomeworkByHomeworkId
    intent: Get a lesson's homework submission
    question: What did a student answer on a particular homework submission?
  phrasing_ops: 4
  slug: evedex-homework-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Invitation API from EVEDEX — 1 operation(s) for invitation.
  name: EVEDEX Invitation API
  phrasing_intents:
  - id: putApiUserByUserIdInvitation
    intent: Replace a user's referral invitation
    question: How do I change the welcome message on a user's referral invitation?
  - id: getApiUserByUserIdInvitation
    intent: Get a user's referral invitation
    question: What does a user's referral invitation look like?
  - id: deleteApiUserByUserIdInvitation
    intent: Delete a user's referral invitation
    question: How do I remove a user's referral invitation?
  - id: postApiUserByUserIdInvitation
    intent: Create a user's referral invitation
    question: How do I set up a referral invitation for a user?
  phrasing_ops: 4
  slug: evedex-invitation-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Journal API from EVEDEX — 1 operation(s) for journal.
  name: EVEDEX Journal API
  phrasing_intents:
  - id: getApiJournalList
    intent: List API call journal entries
    question: Which API calls have been made to the backoffice?
  phrasing_ops: 1
  slug: evedex-journal-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Leaderboard API from EVEDEX — 7 operation(s) for leaderboard.
  name: EVEDEX Leaderboard API
  phrasing_intents:
  - id: getApiLeaderboardWinner
    intent: Get the leaderboard winner
    question: Who won the leaderboard competition?
  - id: getApiLeaderboardNewcomer
    intent: Get the top 100 new players
    question: Who are the top 100 new players by XP?
  - id: getApiLeaderboardPodiumNewcomer
    intent: Get the top 100 new players with podium
    question: Who are the top 100 new players including the podium?
  - id: getApiLeaderboard
    intent: Get the top 100 players over a period
    question: Who are the top 100 players over the last 7 or 30 days?
  - id: getApiLeaderboardPodiumTrading
    intent: Get the top trading competition
    question: Who won the trading competition?
  - id: getApiLeaderboardPodiumReferral
    intent: Get the top referral competition
    question: Who won the 2-week referral contest?
  - id: getApiLeaderboardPodium
    intent: Get the leaderboard podium and top 100 players
    question: Who are the top 100 players by XP on my server this week?
  phrasing_ops: 7
  slug: evedex-leaderboard-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The League API from EVEDEX — 1 operation(s) for league.
  name: EVEDEX League API
  phrasing_intents:
  - id: getApiLeagueList
    intent: List game leagues
    question: Which game leagues are available to play?
  phrasing_ops: 1
  slug: evedex-league-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Lesson API from EVEDEX — 2 operation(s) for lesson.
  name: EVEDEX Lesson API
  phrasing_intents:
  - id: putApiCourseByCourseIdLessonByLessonId
    intent: Update a lesson in a course
    question: How do I change the duration or order of a lesson in a course?
  - id: getApiCourseByCourseIdLessonByLessonId
    intent: Get a lesson in a course
    question: How do I read one lesson from a course by its IDs?
  - id: deleteApiCourseByCourseIdLessonByLessonId
    intent: Delete a lesson from a course
    question: How do I remove a lesson from a course?
  - id: getApiCourseByCourseIdLesson
    intent: List a course's lessons
    question: What lessons are in a course?
  - id: postApiCourseByCourseIdLesson
    intent: Add a lesson to a course
    question: How do I add a new lesson to a course?
  phrasing_ops: 5
  slug: evedex-lesson-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Link API from EVEDEX — 7 operation(s) for link.
  name: EVEDEX Link API
  phrasing_intents:
  - id: putApiUserByUserIdLinkByLinkId
    intent: Replace a referral link
    question: How do I rename or change an existing referral link?
  - id: deleteApiUserByUserIdLinkByLinkId
    intent: Delete a referral link
    question: How do I remove a referral link a user no longer needs?
  - id: getApiUserByUserIdLink
    intent: List a user's referral links
    question: What referral links has a user created?
  - id: postApiUserByUserIdLink
    intent: Create a referral link
    question: How do I create a new referral link for a user?
  - id: getApiUserByUserIdLinkByCode
    intent: Look up a referral link by code
    question: How do I find a referral link from its code?
  - id: getApiUserCheckInvites
    intent: Check a referral link code
    question: Is a given referral link code still valid?
  - id: getApiUserByUserIdLinkRewardBalance
    intent: Get a referral link's reward balance
    question: How many rewards are left on a referral link?
  - id: postApiLinksByCodes
    intent: Create several referral links from codes
    question: Can I bulk-create referral links from a list of codes?
  phrasing_ops: 9
  slug: evedex-link-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Liquidation API from EVEDEX — 1 operation(s) for liquidation.
  name: EVEDEX Liquidation API
  phrasing_intents:
  - id: getApiExchangeLiquidationLevelsByPair
    intent: Get liquidation levels for a market
    question: At what price would a long position in BTC/USDT get liquidated?
  phrasing_ops: 1
  slug: evedex-liquidation-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Lucky Shot API from EVEDEX — 8 operation(s) for lucky shot.
  name: EVEDEX Lucky Shot API
  phrasing_intents:
  - id: getApiLuckyShotWinners
    intent: List lucky shot winners
    question: Who won the lucky shot recently?
  - id: postApiLuckyShot
    intent: Create a lucky shot
    question: How do I create a new lucky shot?
  - id: getApiLuckyShot
    intent: Get the lucky shot
    question: What is the current lucky shot?
  - id: getApiLuckyShotShareByCode
    intent: Get a lucky shot share image
    question: How do I get the image for a lucky shot share?
  - id: postApiLuckyShotShare
    intent: Share a lucky shot image
    question: How do I share a lucky shot as an image?
  - id: postApiLuckyShotSelect
    intent: Select a lucky shot value
    question: How do I pick a value for the lucky shot?
  - id: getApiLuckyShotLevels
    intent: List lucky shot levels
    question: What levels exist in the lucky shot?
  - id: postApiLuckyShotClaim
    intent: Claim a lucky shot
    question: How do I claim a lucky shot?
  phrasing_ops: 9
  slug: evedex-lucky-shot-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Mail API from EVEDEX — 1 operation(s) for mail.
  name: EVEDEX Mail API
  phrasing_intents:
  - id: getApiMailUnsubscribe
    intent: Get the mail unsubscribe link
    question: How do I get the link to unsubscribe from API email notifications?
  phrasing_ops: 1
  slug: evedex-mail-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: contract
  description: The Market API from EVEDEX — 9 operation(s) for market.
  name: EVEDEX Market API
  phrasing_intents:
  - id: getApiPriceByInst
    intent: Get the price of an instrument
    question: What is the current price of a given instrument?
  - id: getApiInstrument
    intent: List available instruments
    question: Which instruments can I trade on the market?
  - id: getApiMarketByInstrumentTrades
    intent: Get historical trades for an instrument
    question: What trades have happened for an instrument over time?
  - id: getApiMarketByInstrumentRecentTrades
    intent: Get recent trades for an instrument
    question: What last trades happened on an instrument?
  - id: getApiMarketPower
    intent: Get power data for an instrument
    question: What power data is available for an instrument?
  - id: getApiMarket
    intent: Get the full market snapshot
    question: What does the overall market look like right now?
  - id: getApiMarketByInstrumentDeep
    intent: Get a book depth for an instrument
    question: Can I see the full order book depth for an instrument?
  - id: getApiMarketAvailableBalance
    intent: Get available balance on the market
    question: How much balance is available on the market?
  phrasing_ops: 9
  slug: evedex-market-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Material API from EVEDEX — 2 operation(s) for material.
  name: EVEDEX Material API
  phrasing_intents:
  - id: putApiCourseByCourseIdLessonByLessonIdMaterialByMaterialId
    intent: Replace a lesson's material
    question: How do I update an existing piece of lesson material?
  - id: deleteApiCourseByCourseIdLessonByLessonIdMaterialByMaterialId
    intent: Delete a lesson's material
    question: How do I remove a piece of lesson material?
  - id: getApiCourseByCourseIdLessonByLessonIdMaterial
    intent: List a lesson's materials
    question: What materials are attached to a lesson?
  - id: postApiCourseByCourseIdLessonByLessonIdMaterial
    intent: Add material to a lesson
    question: How do I add a new material file to a lesson?
  phrasing_ops: 4
  slug: evedex-material-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Message API from EVEDEX — 4 operation(s) for message.
  name: EVEDEX Message API
  phrasing_intents:
  - id: postApiMessageRead
    intent: Mark a bell notification as read
    question: How do I mark a bell notification as read?
  - id: getApiMessage
    intent: List bell notifications
    question: What bell notifications are waiting for me?
  - id: postApiMessage
    intent: Send a bell notification
    question: How do I send a bell notification to a user?
  - id: getApiMessageById
    intent: Get one bell notification
    question: What does a specific bell notification say?
  - id: deleteApiMessageById
    intent: Delete a bell notification
    question: How do I clear a bell notification?
  - id: postApiMessageTelegram
    intent: Send a Telegram message
    question: How do I send a Telegram message to a chat?
  phrasing_ops: 6
  slug: evedex-message-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Module API from EVEDEX — 2 operation(s) for module.
  name: EVEDEX Module API
  phrasing_intents:
  - id: putApiCourseByCourseIdModuleByModuleId
    intent: Update a course module
    question: Can I change the order of a module in a course?
  - id: deleteApiCourseByCourseIdModuleByModuleId
    intent: Remove a module from a course
    question: How do I take a module out of a course?
  - id: postApiCourseByCourseIdModule
    intent: Add a module to a course
    question: How do I add a new module to an existing course?
  phrasing_ops: 3
  slug: evedex-module-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Newcomer API from EVEDEX — 2 operation(s) for newcomer.
  name: EVEDEX Newcomer API
  phrasing_intents:
  - id: getApiLeaderboardNewcomer
    intent: Get the newcomer XP leaderboard
    question: What are the top 100 new players by experience points over the last 7 days?
  - id: getApiLeaderboardPodiumNewcomer
    intent: Get the newcomer leaderboard with podium
    question: Can I see the top 100 new players plus the podium?
  phrasing_ops: 2
  slug: evedex-newcomer-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Notification API from EVEDEX — 1 operation(s) for notification.
  name: EVEDEX Notification API
  phrasing_intents:
  - id: getApiNotificationsWebActivity
    intent: Get API notifications web activity
    question: What API notifications has the web activity endpoint received?
  phrasing_ops: 1
  slug: evedex-notification-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Notifications API from EVEDEX — 6 operation(s) for notifications.
  name: EVEDEX Notifications API
  phrasing_intents:
  - id: postApiNotificationsEmailSend
    intent: Send a template email notification
    question: How do I send a notification email to a user using a template?
  - id: postApiNotificationsSend
    intent: Send a notification event
    question: How do I push a notification event to a user's channels?
  - id: getApiNotificationsList
    intent: List sent notifications
    question: Which notifications have been sent to a user?
  - id: putApiNotificationsTemplatesById
    intent: Replace a notification template
    question: How do I update the text of an existing notification template?
  - id: getApiNotificationsTemplatesById
    intent: Get an API notification template
    question: What does an API notification template contain?
  - id: deleteApiNotificationsTemplatesById
    intent: Delete an API notification template
    question: How do I remove a notification template?
  - id: getApiNotificationsTemplatesList
    intent: List notification templates
    question: What notification templates are available?
  - id: postApiNotificationsTemplates
    intent: Create a notification template
    question: How do I create a new notification template?
  phrasing_ops: 8
  slug: evedex-notifications-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: contract
  description: The Order API from EVEDEX — 15 operation(s) for order.
  name: EVEDEX Order API
  phrasing_intents:
  - id: postApiPositionOpen
    intent: Open a leveraged position
    question: How do I open a leveraged long or short position on a crypto pair?
  - id: getApiOrder
    intent: List or filter my open orders
    question: Which of my open orders are still sitting on the book?
  - id: postApiV2OrderStopLimit
    intent: Place a stop-limit order
    question: How do I buy or sell a crypto pair once the price hits a stop price?
  - id: postApiV2OrderMarket
    intent: Place a market order
    question: How do I buy or sell a crypto pair at the current market price?
  - id: postApiV2OrderLimit
    intent: Place a limit order
    question: How do I buy or sell a crypto pair at a specific price?
  - id: postApiV2OrderMassLimitByInstrument
    intent: Place many limit orders on one instrument
    question: Can I place several limit orders on the same pair at once?
  - id: putApiOrderByOrderIdStopLimit
    intent: Replace a stop-limit order
    question: How do I change the stop and limit prices of an existing stop-limit order?
  - id: putApiOrderByOrderIdLimit
    intent: Replace a limit order
    question: How do I change the price or quantity of an existing limit order?
  phrasing_ops: 16
  slug: evedex-order-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Paysystem API from EVEDEX — 1 operation(s) for paysystem.
  name: EVEDEX Paysystem API
  phrasing_intents:
  - id: getApiPaysystemListByBillId
    intent: List payment systems for a bill
    question: Which payment systems can a customer pay a bill with?
  phrasing_ops: 1
  slug: evedex-paysystem-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Podium API from EVEDEX — 4 operation(s) for podium.
  name: EVEDEX Podium API
  phrasing_intents:
  - id: getApiLeaderboardPodiumNewcomer
    intent: Get the newcomer leaderboard podium
    question: Who are the top 100 new players by XP over the last 7 days?
  - id: getApiLeaderboardPodiumTrading
    intent: Get the trading competition leaderboard
    question: What is the leaderboard for the trading competition?
  - id: getApiLeaderboardPodiumReferral
    intent: Get the referral competition leaderboard
    question: Who is leading the 2-week referral contest?
  - id: getApiLeaderboardPodium
    intent: Get the overall leaderboard podium
    question: Who are the top 100 players by XP over the last 7 or 30 days?
  phrasing_ops: 4
  slug: evedex-podium-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Points API from EVEDEX — 4 operation(s) for points.
  name: EVEDEX Points API
  phrasing_intents:
  - id: getApiPointsSummary
    intent: Get my current points balance
    question: How many points do I have right now?
  - id: postApiPointsShareByAuthId
    intent: Share my points badge
    question: How do I share my points badge on social media?
  - id: getApiPointsHistory
    intent: Get my weekly points history
    question: What was my point total each week?
  - id: postApiPointsClaim
    intent: Claim my unclaimed points
    question: How do I move my unclaimed points into my balance?
  phrasing_ops: 4
  slug: evedex-points-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: contract
  description: The Position API from EVEDEX — 4 operation(s) for position.
  name: EVEDEX Position API
  phrasing_intents:
  - id: getApiPosition
    intent: Get my API position
    question: What is my API position on a given side?
  - id: postApiV2PositionByInstrumentClose
    intent: Close an API position
    question: How do I close an API position on a specific instrument?
  - id: putApiPositionByInstrument
    intent: Set leverage on an API position
    question: Can I change the leverage on an API position?
  - id: getApiPositionHistory
    intent: Get API position history
    question: Which API positions have I opened or closed?
  phrasing_ops: 4
  slug: evedex-position-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Product API from EVEDEX — 3 operation(s) for product.
  name: EVEDEX Product API
  phrasing_intents:
  - id: getAuthUserProductList
    intent: List products the signed-in user has access to
    question: Which products can the user who is signed in to the auth service see?
  - id: getApiProductList
    intent: List all products in the API
    question: What products are available in the product API?
  - id: getApiProductByProductId
    intent: Get a product by its ID
    question: How do I look up one product by its ID?
  phrasing_ops: 3
  slug: evedex-product-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Public profile API from EVEDEX — 2 operation(s) for public profile.
  name: EVEDEX Public profile API
  phrasing_intents:
  - id: getAuthPublicByIdProfile
    intent: Get a public profile by user ID
    question: How do I look up a public profile from a user ID?
  - id: getApiPublicByAuthIdProfile
    intent: Get a public profile by auth ID
    question: How do I get a public profile using an auth ID?
  phrasing_ops: 2
  slug: evedex-public-profile-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Push API from EVEDEX — 1 operation(s) for push.
  name: EVEDEX Push API
  phrasing_intents:
  - id: deleteApiPushByDeviceId
    intent: Unregister a device from push notifications
    question: How do I stop push notifications for a device?
  - id: postApiPushByDeviceId
    intent: Register a device for push notifications
    question: How do I register a mobile device for push notifications?
  phrasing_ops: 2
  slug: evedex-push-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Quest API from EVEDEX — 4 operation(s) for quest.
  name: EVEDEX Quest API
  phrasing_intents:
  - id: getApiQuest
    intent: List API quests
    question: Which API quests are available to my account?
  - id: getApiQuestPartner
    intent: Get my API quest partner
    question: Who is my API quest partner?
  - id: getApiQuestPublic
    intent: List public API quests
    question: What public API quests are available?
  - id: getApiQuestByQuestId
    intent: Get an API quest
    question: How do I look up one API quest by its ID?
  phrasing_ops: 4
  slug: evedex-quest-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Question API from EVEDEX — 2 operation(s) for question.
  name: EVEDEX Question API
  phrasing_intents:
  - id: putApiCourseByCourseIdLessonByLessonIdQuestionByQuestionId
    intent: Replace a lesson question
    question: How do I correct a typo in a question inside a lesson?
  - id: deleteApiCourseByCourseIdLessonByLessonIdQuestionByQuestionId
    intent: Delete a lesson question
    question: How do I remove a question from a lesson?
  - id: getApiCourseByCourseIdLessonByLessonIdQuestion
    intent: List questions in a lesson
    question: What questions are in a particular lesson?
  - id: postApiCourseByCourseIdLessonByLessonIdQuestion
    intent: Add a question to a lesson
    question: How do I add a new question to a lesson?
  phrasing_ops: 4
  slug: evedex-question-api
- baseURL: https://game-api.evedex.com
  baseurl_source: contract
  description: The Redirect API from EVEDEX — 6 operation(s) for redirect.
  name: EVEDEX Redirect API
  phrasing_intents:
  - id: getApiRedirectByQuestId
    intent: Get a redirect for a quest
    question: How do I get the redirect URL for a player's quest?
  - id: getApiRedirectShortLinkByCode
    intent: Get a redirect for a short link code
    question: How do I resolve a short link code to its redirect?
  - id: getApiRedirectPartner
    intent: Get the partner redirect URL
    question: Where does the partner redirect point to?
  - id: getApiRedirectPartnerByCode
    intent: Get a partner redirect by code
    question: How do I get the partner redirect for a given code?
  - id: getApiRedirectInvite
    intent: Get the invite redirect URL
    question: Where does the invite redirect point to?
  - id: getApiRedirectInviteByCode
    intent: Get an invite redirect by code
    question: How do I get the invite redirect for a given code?
  phrasing_ops: 6
  slug: evedex-redirect-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Referral API from EVEDEX — 1 operation(s) for referral.
  name: EVEDEX Referral API
  phrasing_intents:
  - id: getApiReferralList
    intent: List referral codes
    question: Which referral codes have been issued?
  phrasing_ops: 1
  slug: evedex-referral-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The ReferralCompetition API from EVEDEX — 1 operation(s) for referralcompetition.
  name: EVEDEX Referral Competition API
  phrasing_intents:
  - id: getApiLeaderboardPodiumReferral
    intent: Get the referral competition leaderboard
    question: Who is leading the two-week EVEDEX referral contest?
  phrasing_ops: 1
  slug: evedex-referralcompetition-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: declared
  description: The Refund API from EVEDEX — 1 operation(s) for refund.
  name: EVEDEX Refund API
  phrasing_intents:
  - id: postApiRefundByBillId
    intent: Refund a bill
    question: How do I refund a customer's bill?
  phrasing_ops: 1
  slug: evedex-refund-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Registration request API from EVEDEX — 3 operation(s) for registration request.
  name: EVEDEX Registration request API
  phrasing_intents:
  - id: postApiRegRequestByRequestIdReject
    intent: Reject an API registration request
    question: How do I reject a referral API registration request?
  - id: getApiRegRequest
    intent: List API registration requests
    question: Which API registration requests are waiting for review?
  - id: postApiRegRequest
    intent: Register a referral API user
    question: How do I register a new user for the API referral program?
  - id: postApiRegRequestByRequestIdApprove
    intent: Approve an API registration request
    question: How do I approve a referral API registration request?
  phrasing_ops: 4
  slug: evedex-registration-request-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Reward API from EVEDEX — 8 operation(s) for reward.
  name: EVEDEX Reward API
  phrasing_intents:
  - id: getApiReward
    intent: Get the game's reward API
    question: What does the game reward API return?
  - id: getApiRewardHistory
    intent: Get reward grant history
    question: Who was given rewards and when?
  - id: postApiRewardClaim
    intent: Claim a quest reward
    question: How do I claim a quest reward?
  - id: postApiRewardPoints
    intent: Award points to a user
    question: How do I give a player points?
  - id: postApiRewardLuckyshotTicket
    intent: Award LuckyShot tickets
    question: How do I give a player LuckyShot tickets?
  - id: postApiRewardCollectableTicket
    intent: Award collectable tickets
    question: How do I give a player collectable tickets?
  - id: postApiRewardBundle
    intent: Award a bundle of rewards
    question: How do I give a player points, LuckyShot and collectable tickets in one call?
  - id: postApiRewardAdjustXp
    intent: Adjust a player's XP
    question: How do I change a player's XP in both databases?
  phrasing_ops: 8
  slug: evedex-reward-api
- baseURL: https://bridge-middleware-api.evedex.com
  baseurl_source: declared
  description: The Rhino API from EVEDEX — 2 operation(s) for rhino.
  name: EVEDEX Rhino API
  phrasing_intents:
  - id: getApiRhinoDepositAddress
    intent: Get a Rhino deposit address
    question: Where should a user deposit funds to a Rhino chain?
  - id: getApiDepositRhinoDepositAddress
    intent: Get a deposit address for a deposit endpoint
    question: What deposit address does the deposit endpoint return?
  phrasing_ops: 2
  slug: evedex-rhino-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Service API from EVEDEX — 2 operation(s) for service.
  name: EVEDEX Service API
  phrasing_intents:
  - id: getAuthUserMeService
    intent: Get the current user's service
    question: Which service is the logged-in user authenticated against?
  - id: postAuthUserByIdService
    intent: Create a user for a service
    question: How do I create a user for a specific service?
  phrasing_ops: 2
  slug: evedex-service-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Session API from EVEDEX — 5 operation(s) for session.
  name: EVEDEX Session API
  phrasing_intents:
  - id: getAuthUserSessions
    intent: List my active auth sessions
    question: Which devices have I logged in to?
  - id: putAuthSession
    intent: Replace my auth session
    question: How do I refresh my current auth session?
  - id: postAuthSessionMetadata
    intent: Add metadata to auth sessions
    question: Can I tag several auth sessions with metadata at once?
  - id: getAuthSessionHistory
    intent: Search auth session history
    question: Which sessions were used on a particular wallet?
  - id: postAuthSessionFirst
    intent: Create a new auth session
    question: How do I start a fresh auth session?
  phrasing_ops: 5
  slug: evedex-session-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The ShareContent API from EVEDEX — 2 operation(s) for sharecontent.
  name: EVEDEX Share Content API
  phrasing_intents:
  - id: putApiShareContentByShareContentId
    intent: Replace a shareable content item
    question: How do I update the text or images on a shareable content item?
  - id: deleteApiShareContentByShareContentId
    intent: Delete a shareable content item
    question: How do I remove a shareable content item I no longer need?
  - id: getApiShareContent
    intent: List shareable content items
    question: Which shareable content items exist for a given social type?
  - id: postApiShareContent
    intent: Create a shareable content item
    question: How do I create a new shareable content item for social media?
  phrasing_ops: 4
  slug: evedex-sharecontent-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Simulator API from EVEDEX — 2 operation(s) for simulator.
  name: EVEDEX Simulator API
  phrasing_intents:
  - id: postApiSimulatorResultsShare
    intent: Share a simulator result
    question: How do I share a simulated trade result with a referral code?
  - id: getApiSimulatorByPageIdShareByCode
    intent: Get a shared simulator result
    question: How do I open a shared simulator result by code?
  phrasing_ops: 2
  slug: evedex-simulator-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Skill API from EVEDEX — 6 operation(s) for skill.
  name: EVEDEX Skill API
  phrasing_intents:
  - id: getApiSkillList
    intent: List skills available to the API
    question: Which skills can my API client use?
  - id: getApiSkill
    intent: Get the API skill
    question: What skill does the game API use for its operations?
  - id: postApiSkillSelect
    intent: Select a skill for the API
    question: How do I choose a skill for my API client?
  - id: getApiSkillPublic
    intent: List public skills
    question: Which skills are public?
  - id: postApiSkillFlush
    intent: Flush the API skill selection
    question: How do I clear the API's skill selection?
  - id: postApiSkillClaim
    intent: Claim an artifact with a skill
    question: How do I claim an artifact with a skill?
  phrasing_ops: 6
  slug: evedex-skill-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The SmartAccount API from EVEDEX — 2 operation(s) for smartaccount.
  name: EVEDEX Smart Account API
  phrasing_intents:
  - id: postAuthSmartAccountValidate
    intent: Validate a smart account for authentication
    question: How do I validate a smart account for authentication?
  - id: postApiSmartAccountValidate
    intent: Validate a smart account for API access
    question: How do I validate a smart account for API access?
  phrasing_ops: 2
  slug: evedex-smartaccount-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Statistics API from EVEDEX — 6 operation(s) for statistics.
  name: EVEDEX Statistics API
  phrasing_intents:
  - id: getAuthStatisticsTotal
    intent: Get total authentication statistics
    question: What are the overall auth statistics for my account?
  - id: getAuthStatisticsOnlineUsers
    intent: Get online user counts for auth
    question: How many users are currently online in the auth system?
  - id: getAuthStatisticsCharts
    intent: Get auth statistics charts
    question: Can I get a chart of authentication statistics over a date range?
  - id: getApiPublicStatisticsTotal
    intent: Get total public API statistics
    question: What are the overall public API statistics?
  - id: getApiPublicStatisticsOnlineUsers
    intent: Get online user counts for public API
    question: How many users are currently online for the public API?
  - id: getApiPublicStatisticsCharts
    intent: Get public API usage charts
    question: Can I pull the public API consumption chart for a time range?
  phrasing_ops: 6
  slug: evedex-statistics-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Statistics details API from EVEDEX — 2 operation(s) for statistics details.
  name: EVEDEX Statistics details API
  phrasing_intents:
  - id: getApiAffiliateStatisticsVolumes
    intent: Get affiliate volume statistics
    question: How much volume has a given affiliate generated?
  - id: getApiAffiliateStatisticsByUserId
    intent: Get an affiliate's statistics
    question: What are the overall statistics for a specific affiliate?
  phrasing_ops: 2
  slug: evedex-statistics-details-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The Statistics List API from EVEDEX — 3 operation(s) for statistics list.
  name: EVEDEX Statistics List API
  phrasing_intents:
  - id: getApiAffiliateStatisticsEvents
    intent: List affiliate sign-up events
    question: How do I see the events that triggered affiliate sign-ups?
  - id: getApiAffiliateStatisticsSingup
    intent: List users who signed up through an affiliate
    question: Which users signed up through my affiliate link?
  - id: getApiAffiliateStatistics
    intent: Summarize affiliate sign-ups
    question: What are the totals for my affiliate sign-ups?
  phrasing_ops: 3
  slug: evedex-statistics-list-api
- baseURL: https://ai-strategies-api.evedex.com
  baseurl_source: declared
  description: The Strategy API from EVEDEX — 4 operation(s) for strategy.
  name: EVEDEX Strategy API
  phrasing_intents:
  - id: putApiUserStrategy
    intent: Replace my trading strategy
    question: How do I overwrite the strategy my API user already has?
  - id: deleteApiUserStrategy
    intent: Delete my trading strategy
    question: How do I delete the strategy my API user runs?
  - id: getApiUserStrategy
    intent: Get my trading strategy
    question: What strategy is my API user running?
  - id: postApiUserStrategy
    intent: Create a trading strategy
    question: How do I set up a new strategy for my API user?
  - id: getApiStrategyPairs
    intent: List strategy pairs
    question: Which trading pairs does the strategy service support?
  - id: getApiStrategyBest
    intent: Get the best strategy
    question: Which strategy is currently ranked best?
  - id: getApiStrategy
    intent: Get a strategy for a pair and timeframe
    question: What does a strategy look like for a given pair and timeframe?
  phrasing_ops: 7
  slug: evedex-strategy-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: declared
  description: The Subscription API from EVEDEX — 4 operation(s) for subscription.
  name: EVEDEX Subscription API
  phrasing_intents:
  - id: postApiBillingSubscriptionBySubscriptionIdPayment
    intent: Pay a subscription billing invoice
    question: How do I pay a subscription's billing invoice?
  - id: getApiSubscriptionList
    intent: List API subscriptions
    question: Which API subscriptions do I have?
  - id: getApiSubscriptionBySubscriptionId
    intent: Get an API subscription
    question: What are the details of one API subscription?
  - id: postApiBillingSubscriptionsBySubscriptionIdCancel
    intent: Cancel an API subscription
    question: How do I cancel an API subscription?
  phrasing_ops: 4
  slug: evedex-subscription-api
- baseURL: https://academy.evedex.com
  baseurl_source: declared
  description: The Subtitle API from EVEDEX — 2 operation(s) for subtitle.
  name: EVEDEX Subtitle API
  phrasing_intents:
  - id: putApiCourseByCourseIdLessonByLessonIdMaterialByMaterialIdSubtitleBySubtitleId
    intent: Replace a lesson subtitle
    question: How do I update the subtitle file for a lesson?
  - id: deleteApiCourseByCourseIdLessonByLessonIdMaterialByMaterialIdSubtitleBySubtitleId
    intent: Delete a course lesson subtitle
    question: How do I remove a subtitle from a course lesson?
  - id: postApiCourseByCourseIdLessonByLessonIdMaterialByMaterialIdSubtitle
    intent: Add a subtitle to a lesson
    question: How do I add a subtitle to a lesson material?
  phrasing_ops: 3
  slug: evedex-subtitle-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The System API from EVEDEX — 2 operation(s) for system.
  name: EVEDEX System API
  phrasing_intents:
  - id: getApiPing
    intent: Ping the API server
    question: Is the API server up and responding?
  - id: getAuthPing
    intent: Ping the auth server
    question: Is the authentication server up?
  phrasing_ops: 2
  slug: evedex-system-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The Tag API from EVEDEX — 5 operation(s) for tag.
  name: EVEDEX Tag API
  phrasing_intents:
  - id: getApiTag
    intent: Get an API tag
    question: What does a particular API tag contain?
  - id: postApiTag
    intent: Create an API tag
    question: How do I create a new tag for API resources?
  - id: getApiTagUsers
    intent: List users tagged with API tags
    question: Which users carry a given API tag?
  - id: putApiTagByTagId
    intent: Replace an API tag
    question: How do I rename an existing API tag?
  - id: deleteApiTagByTagId
    intent: Delete an API tag
    question: How do I delete an API tag?
  - id: postApiTagUserByUserIdUnassign
    intent: Unassign tags from a user
    question: How do I remove tags from a user?
  - id: postApiTagUserByUserId
    intent: Tag a user with tags
    question: How do I tag a user with several tags?
  phrasing_ops: 7
  slug: evedex-tag-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Tariff API from EVEDEX — 4 operation(s) for tariff.
  name: EVEDEX Tariff API
  phrasing_intents:
  - id: putAuthUserByIdTariff
    intent: Change a student's tariff dates
    question: How do I change when a student's tariff starts and ends?
  - id: getAuthUserByIdTariff
    intent: List a student's tariffs
    question: Which tariffs are on a student's account?
  - id: postAuthUserByIdTariff
    intent: Create a student tariff
    question: How do I issue a new tariff to a student?
  - id: getAuthUserByIdTariffActive
    intent: Get a student's active tariff
    question: What tariff is currently active for a student?
  - id: postAuthUserByIdTariffCancel
    intent: Cancel a student's active tariff
    question: How do I cancel a student's active tariff?
  - id: putApiTariffUserByAuthId
    intent: Replace a tariff user record
    question: How do I update an existing tariff user record for a user?
  - id: postApiTariffUserByAuthId
    intent: Create a tariff user record
    question: How do I record a new tariff user for a user?
  phrasing_ops: 7
  slug: evedex-tariff-api
- baseURL: https://auth-api.evedex.com
  baseurl_source: declared
  description: The Telegram API from EVEDEX — 5 operation(s) for telegram.
  name: EVEDEX Telegram API
  phrasing_intents:
  - id: deleteAuthTelegramProfile
    intent: Delete my Telegram login profile
    question: How do I unlink my Telegram account from my login profile?
  - id: postAuthTelegramBotDeepLinkForStartInternal
    intent: Create an internal Telegram deep link for start
    question: Can my app generate a Telegram deep link for a user to start the login flow?
  - id: getAuthTelegramBotDeepLinkForStart
    intent: Get the Telegram deep link for start
    question: Where do I get the Telegram deep link a user needs to start?
  - id: postApiTelegramWebhook
    intent: Set a Telegram webhook for API events
    question: How do I receive Telegram messages from the API?
  - id: getApiTelegramLink
    intent: Get the Telegram link for API messages
    question: Which Telegram link do I use to send API messages?
  phrasing_ops: 5
  slug: evedex-telegram-api
- baseURL: https://notifications-api.evedex.com
  baseurl_source: declared
  description: The Template API from EVEDEX — 2 operation(s) for template.
  name: EVEDEX Template API
  phrasing_intents:
  - id: putApiTemplatesById
    intent: Replace an API template
    question: How do I update the text of an existing API notification template?
  - id: getApiTemplatesById
    intent: Get an API template
    question: Can I fetch one API template by its id?
  - id: deleteApiTemplatesById
    intent: Delete an API template
    question: Can I delete an API template I no longer use?
  - id: getApiTemplates
    intent: List API templates
    question: Which API templates exist for a given channel?
  - id: postApiTemplates
    intent: Create an API template
    question: How do I create a new API template for a channel?
  phrasing_ops: 5
  slug: evedex-template-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The TpSl API from EVEDEX — 3 operation(s) for tpsl.
  name: EVEDEX Tp Sl API
  phrasing_intents:
  - id: putApiTpslByInstrumentById
    intent: Replace a take-profit or stop-loss order
    question: How do I change an existing tpsl order on a position?
  - id: deleteApiTpslByInstrumentById
    intent: Delete a take-profit or stop-loss order
    question: Can I remove a tpsl order I no longer want?
  - id: getApiTpsl
    intent: List take-profit and stop-loss orders
    question: Which take-profit and stop-loss orders do I have open?
  - id: postApiTpslByInstrument
    intent: Place a take-profit or stop-loss order
    question: How do I set a take-profit or stop-loss on a position?
  phrasing_ops: 4
  slug: evedex-tpsl-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Trade signal API from EVEDEX — 2 operation(s) for trade signal.
  name: EVEDEX Trade signal API
  phrasing_intents:
  - id: getApiTradeSignal
    intent: Get a trade signal
    question: What trade signal is currently set?
  - id: postApiTradeSignal
    intent: Create a trade signal
    question: How do I send a buy or sell signal to the exchange?
  - id: getApiTradeSignalById
    intent: Get a trade signal by id
    question: How do I look up one trade signal by id?
  phrasing_ops: 3
  slug: evedex-trade-signal-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Trading Platform API from EVEDEX — 5 operation(s) for trading platform.
  name: EVEDEX Trading Platform API
  phrasing_intents:
  - id: putApiTradingPlatformPairByPairId
    intent: Replace a trading pair's settings
    question: How do I change the spread and depth of a trading pair?
  - id: getApiTradingPlatformPairByPairIdOrderBook
    intent: Get a trading pair's order book
    question: What are the current bids and asks for a trading pair?
  - id: getApiTradingPlatformPair
    intent: List trading pairs
    question: Which trading pairs are configured?
  - id: postApiTradingPlatformPair
    intent: Create a trading pair
    question: How do I add a new trading pair?
  - id: putApiTradingPlatformAccountByAccountId
    intent: Replace a trading account's settings
    question: How do I change an account's risk levels or order TTL?
  - id: getApiTradingPlatformAccount
    intent: List trading accounts
    question: Which trading accounts are configured?
  - id: postApiTradingPlatformAccount
    intent: Create a trading account
    question: How do I create a new trading account?
  phrasing_ops: 7
  slug: evedex-trading-platform-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The TradingCompetition API from EVEDEX — 1 operation(s) for tradingcompetition.
  name: EVEDEX Trading Competition API
  phrasing_intents:
  - id: getApiLeaderboardPodiumTrading
    intent: Get the top trading leaderboard
    question: Who are the top traders in the EVEDEX trading competition?
  phrasing_ops: 1
  slug: evedex-tradingcompetition-api
- baseURL: https://partner-api.evedex.com
  baseurl_source: declared
  description: The TradingVolume API from EVEDEX — 1 operation(s) for tradingvolume.
  name: EVEDEX Trading Volume API
  phrasing_intents:
  - id: getApiTradingVolumeReferralInfo
    intent: Get a referral's trading volume
    question: How much trading volume has a particular referral generated?
  phrasing_ops: 1
  slug: evedex-tradingvolume-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: contract
  description: The Transfer API from EVEDEX — 8 operation(s) for transfer.
  name: EVEDEX Transfer API
  phrasing_intents:
  - id: getApiBridgeTransfer
    intent: List transfers through the bridge
    question: How do I see transfers that went through the bridge?
  - id: putApiTransferSettings
    intent: Turn transfers on or off
    question: How do I turn transfers on?
  - id: getApiTransferSettings
    intent: Get transfer settings
    question: What transfer settings are enabled?
  - id: postApiTransferRefund
    intent: Refund a transfer
    question: How do I refund a failed transfer?
  - id: getApiTransfer
    intent: List transfers for a smart account
    question: How do I list transfers for a smart account?
  - id: postApiTransferAmlUnlock
    intent: Unlock a transfer for AML
    question: How do I unlock a transfer that was flagged for AML?
  - id: postApiTransferAmlAllowFutureDeposits
    intent: Allow future deposits for an auth
    question: How do I allow future deposits for an auth?
  - id: getApiTransferDetail
    intent: Get a transfer's detail
    question: How do I look up a transfer by its target?
  phrasing_ops: 9
  slug: evedex-transfer-api
- baseURL: https://academy.evedex.com
  baseurl_source: contract
  description: The User API from EVEDEX — 74 operation(s) for user.
  name: EVEDEX User API
  phrasing_intents:
  - id: getApiUserMe
    intent: Get the logged-in user's profile
    question: How do I see which user my API key belongs to?
  - id: postApiUserAccount
    intent: Create a user account
    question: How do I create a new user account?
  - id: postAuthUserSubscriptionsLookup
    intent: Look up subscriptions for Auth IDs
    question: Can I check which subscriptions a list of Auth IDs have?
  - id: getAuthUserMediaList
    intent: List media for a user
    question: How do I get the media a user has uploaded?
  - id: getAuthUserByAuthIdBalance
    intent: Get a user's balance by Auth ID
    question: How much money does a user have in their account?
  - id: getAuthUserBalance
    intent: Get my own balance
    question: How much money is in my account?
  - id: putAuthUserById
    intent: Change a user's role
    question: How do I change a user's role?
  - id: deleteAuthUserById
    intent: Delete a user
    question: How do I delete a user account?
  phrasing_ops: 86
  slug: evedex-user-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The UserImage API from EVEDEX — 1 operation(s) for userimage.
  name: EVEDEX User Image API
  phrasing_intents:
  - id: getApiUserImageCheck
    intent: Check whether a user has an image
    question: Has the user uploaded an image yet?
  phrasing_ops: 1
  slug: evedex-userimage-api
- baseURL: https://bridge-middleware-api.evedex.com
  baseurl_source: declared
  description: The Wallet API from EVEDEX — 1 operation(s) for wallet.
  name: EVEDEX Wallet API
  phrasing_intents:
  - id: getApiWallet
    intent: Get the API wallet
    question: Which wallet address does the API wallet hold?
  - id: postApiWallet
    intent: Create an API wallet
    question: How do I create an API wallet for a user?
  phrasing_ops: 2
  slug: evedex-wallet-api
- baseURL: https://billing-api.evedex.com
  baseurl_source: contract
  description: The Webhook API from EVEDEX — 3 operation(s) for webhook.
  name: EVEDEX Webhook API
  phrasing_intents:
  - id: postApiWebhookByPaymentService
    intent: Create a webhook for a payment service
    question: How do I get QuickNode transfer events sent to my endpoint?
  - id: postApiWebhookQuickNodeTransferByNetwork
    intent: Create a QuickNode transfer webhook
    question: How do I receive QuickNode transfer events on a specific network?
  - id: postApiWebhookEllipticAlert
    intent: Create an Elliptic alert webhook
    question: How do I get Elliptic alerts sent to my endpoint?
  phrasing_ops: 3
  slug: evedex-webhook-api
- baseURL: https://game-api.evedex.com
  baseurl_source: declared
  description: The Winner API from EVEDEX — 1 operation(s) for winner.
  name: EVEDEX Winner API
  phrasing_intents:
  - id: getApiLeaderboardWinner
    intent: Get the leaderboard winner
    question: Who won the leaderboard for a given competition?
  phrasing_ops: 1
  slug: evedex-winner-api
- baseURL: https://backoffice-api.private.evedex.com
  baseurl_source: declared
  description: The Withdraw API from EVEDEX — 3 operation(s) for withdraw.
  name: EVEDEX Withdraw API
  phrasing_intents:
  - id: postApiWithdrawUnblock
    intent: Unblock a blocked withdrawal
    question: How do I lift a hold on a withdrawal that was blocked for risk?
  - id: postApiWithdrawReject
    intent: Reject a withdrawal
    question: How do I reject a withdrawal that was flagged?
  - id: getApiWithdrawBlockedList
    intent: List blocked withdrawals
    question: Which withdrawals are currently blocked for a user?
  phrasing_ops: 3
  slug: evedex-withdraw-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Yield API from EVEDEX — 2 operation(s) for yield.
  name: EVEDEX Yield API
  phrasing_intents:
  - id: getApiUserYieldStatus
    intent: Check my yield status
    question: Is my yield account active?
  - id: getApiPublicYieldApr
    intent: Get the public yield APR
    question: What is the current annual yield APR?
  phrasing_ops: 2
  slug: evedex-yield-api
- baseURL: https://exchange-api.evedex.com
  baseurl_source: declared
  description: The Oauth API from EVEDEX — 5 operation(s) for oauth.
  name: EVEDEX OAUTH API
  phrasing_intents:
  - id: deleteApiOauthRequestById
    intent: Delete an API OAuth request
    question: How do I revoke an API OAuth request I no longer need?
  - id: getApiOauthRequestList
    intent: List API OAuth requests
    question: Which API OAuth requests have been made for my integration?
  - id: getApiOauth
    intent: Get an API OAuth request
    question: How do I look up one API OAuth request by integration ID?
  - id: postApiOauthDeny
    intent: Deny an API OAuth request
    question: How do I reject an API OAuth request?
  - id: postApiOauthApprove
    intent: Approve an API OAuth request
    question: How do I approve an API OAuth request and get an API key?
  phrasing_ops: 5
  slug: evedex-oauth-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The API Key API from EVEDEX — 3 operation(s) for api key.
  name: EVEDEX API Key API
  phrasing_intents:
  - id: postAuthApiKeyVerify
    intent: Verify an API key
    question: How do I check whether an API key is valid?
  - id: postAuthApiKeySync
    intent: Create an API key sync record
    question: Can I create an API key sync entry that expires on a specific date?
  - id: postAuthApiKeyDisable
    intent: Disable an API key
    question: How do I deactivate an API key?
  phrasing_ops: 3
  slug: evedex-api-key-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Mobile App API from EVEDEX — 9 operation(s) for mobile app.
  name: EVEDEX Mobile App API
  phrasing_intents:
  - id: putApiMobileAppBlockedVersionById
    intent: Replace a mobile app block version
    question: How do I change the message on an existing app block version?
  - id: getApiMobileAppBlockedVersionById
    intent: Get a mobile app block version
    question: What does a particular mobile app block version cover?
  - id: getApiMobileAppBlockedVersionList
    intent: List mobile app block versions
    question: Which app block versions are configured?
  - id: postApiMobileAppBlockedVersion
    intent: Block a mobile app version range
    question: How do I block an old version of the mobile app?
  - id: putApiMobileAppBlockedSdkVersionById
    intent: Replace a mobile SDK block version
    question: How do I change the message on an existing SDK block version?
  - id: getApiMobileAppBlockedSdkVersionById
    intent: Get a mobile SDK block version
    question: What does a particular mobile SDK block version cover?
  - id: getApiMobileAppBlockedSdkVersionList
    intent: List mobile SDK block versions
    question: Which SDK block versions are configured?
  - id: postApiMobileAppBlockedSdkVersion
    intent: Block a mobile SDK version range
    question: How do I block an old version of the mobile SDK?
  phrasing_ops: 13
  slug: evedex-mobile-app-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Payment Service API from EVEDEX — 1 operation(s) for payment service.
  name: EVEDEX Payment Service API
  phrasing_intents:
  - id: getApiPaymentService
    intent: Get the payment service endpoint
    question: Where is the payment service endpoint?
  phrasing_ops: 1
  slug: evedex-payment-service-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Promo Codes API from EVEDEX — 4 operation(s) for promo codes.
  name: EVEDEX Promo Codes API
  phrasing_intents:
  - id: putApiPromocodesById
    intent: Replace a promo code
    question: How do I change the reward on an existing promo code?
  - id: postApiPromocodesRedeem
    intent: Redeem a promo code
    question: How do I redeem a promo code and claim the reward?
  - id: getApiPromocodesList
    intent: List promo codes
    question: Which promo codes have I created?
  - id: postApiPromocodes
    intent: Create a promo code
    question: How do I create a new promo code with a reward?
  phrasing_ops: 4
  slug: evedex-promo-codes-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Short Link API from EVEDEX — 3 operation(s) for short link.
  name: EVEDEX Short Link API
  phrasing_intents:
  - id: putApiUserByUserIdShortLinkByShortLinkId
    intent: Replace a user's short link
    question: How do I change the destination of a short link a user already owns?
  - id: deleteApiUserByUserIdShortLinkByShortLinkId
    intent: Delete a user's short link
    question: How do I remove a short link a user created?
  - id: getApiUserByUserIdShortLink
    intent: List a user's short links
    question: What short links has a user created?
  - id: postApiUserByUserIdShortLink
    intent: Create a short link for a user
    question: How do I create a short link for a user?
  - id: getApiUserShortLinkCheck
    intent: Check whether a short link code exists
    question: Is a short link code already taken?
  phrasing_ops: 5
  slug: evedex-short-link-api
- baseURL: https://docs.evedex.com
  baseurl_source: declared
  description: The Sub Account API from EVEDEX — 7 operation(s) for sub account.
  name: EVEDEX Sub Account API
  phrasing_intents:
  - id: putAuthSubAccountById
    intent: Archive or unarchive a sub-account
    question: Can I archive a sub-account by its ID?
  - id: putAuthSubAccountByIdUnarchive
    intent: Restore an archived sub-account
    question: Can I unarchive a sub-account I archived earlier?
  - id: postAuthSubAccountSwitch
    intent: Switch to a sub-account
    question: How do I switch my session to a different sub-account?
  - id: getAuthSubAccountList
    intent: List sub-accounts
    question: Which sub-accounts exist on my account?
  - id: postAuthSubAccountCreate
    intent: Create a sub-account
    question: How do I create a new sub-account on a network?
  - id: getAuthSubAccountByParentIdByIdCheck
    intent: Check a sub-account under a parent
    question: Is a sub-account I created under my parent account still valid?
  - id: putAuthSubAccountByIdArchive
    intent: Archive a sub-account
    question: How do I archive a sub-account?
  phrasing_ops: 7
  slug: evedex-sub-account-api
artifact_total: 122
asyncapis:
- description: ''
  name: Evedex Centrifugo Events
  slug: evedex-centrifugo-events
common:
- group: other
  href: https://artifacts.apis.io/evedex/capabilities/evedex-capability-edges.yml
  title: EVEDEX Business Capability Map
  type: CapabilityMap
  url: capabilities/evedex-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-market-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-market-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-referral-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-referral-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-notifications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-notifications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-academy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-academy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-game-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-game-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-billing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-billing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-bridge-middleware-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-bridge-middleware-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-ai-strategies-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-ai-strategies-overlay.yaml
- group: other
  href: https://artifacts.apis.io/evedex/overlays/evedex-backoffice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evedex-backoffice-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evedex.com/developers/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evedex.com/developers/developers
- group: docs
  title: ''
  type: APIReference
  url: https://swagger.evedex.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evedex.com/developers/developers/toolkit
- group: operate
  title: ''
  type: Support
  url: https://help.evedex.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.evedex.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evedex-official
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.evedex.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.evedex.com/key-features-and-components/trading-platform-and-matching-engine/trading-fees
- group: start
  title: ''
  type: SignUp
  url: https://exchange.evedex.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.evedex.com/legal/global/terms-of-use-global
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.evedex.com/legal/global/privacy-policy-global
- group: company
  title: ''
  type: Website
  url: https://evedex.com/
- group: auth
  href: https://artifacts.apis.io/evedex/authentication/evedex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evedex-authentication.yml
- group: agent
  href: https://artifacts.apis.io/evedex/agentic-access/evedex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evedex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/evedex/security/evedex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evedex-domain-security.yml
- group: build
  href: https://artifacts.apis.io/evedex/packages/evedex-packages.yml
  title: ''
  type: Packages
  url: packages/evedex-packages.yml
- group: build
  href: https://artifacts.apis.io/evedex/packages/evedex-packages.yml
  title: ''
  type: SDKs
  url: packages/evedex-packages.yml
- group: agent
  href: https://artifacts.apis.io/evedex/llms/evedex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evedex-llms.txt
- group: agent
  href: https://artifacts.apis.io/evedex/mcp/evedex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/evedex-mcp.yml
- group: design
  href: https://artifacts.apis.io/evedex/conventions/evedex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evedex-conventions.yml
- group: design
  href: https://artifacts.apis.io/evedex/errors/evedex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evedex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evedex/lifecycle/evedex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evedex-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evedex.com/
- group: design
  href: https://artifacts.apis.io/evedex/conformance/evedex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evedex-conformance.yml
- group: design
  href: https://artifacts.apis.io/evedex/data-model/evedex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evedex-data-model.yml
- group: start
  href: https://artifacts.apis.io/evedex/sandbox/evedex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evedex-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/evedex/rate-limits/evedex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evedex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evedex/plans/evedex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evedex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evedex/asyncapi/evedex-centrifugo-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/evedex-centrifugo-events.yml
- group: agent
  href: https://artifacts.apis.io/evedex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/evedex/terms/evedex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evedex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evedex/privacy/evedex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evedex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evedex/eligibility/evedex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evedex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evedex/ai-preferences/evedex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evedex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evedex/data-license/evedex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evedex-data-license.yml
created: '2026-08-26'
description: EVEDEX is a hybrid decentralized perpetual-futures exchange built on Arbitrum (Layer 3) that pairs an off-chain order book and matching engine with on-chain settlement and full self-custody, so users trade at centralized-exchange latency without surrendering their keys. Its public developer program spans eleven live OpenAPI 3.1.0 services totalling 557 operations — Auth, Exchange, Market Data, Referral/Affiliate, Notifications, Academy, Game, Billing, Bridge Middleware, AI Strategies and Backoffice — all published from a single Swagger UI at swagger.evedex.com. Authentication is either an X-API-Key issued from the exchange UI or a short-lived JWT minted through EIP-4361 Sign-In with Ethereum, and every write that moves value (order creation, replacement, position closure, withdrawal) additionally requires an EIP-712 typed-data signature from the user's own wallet. Asynchronous state is delivered over seventeen documented Centrifugo WebSocket channels using a snapshot-plus-updates
  consistency pattern. EVEDEX ships an official TypeScript SDK (@evedex/exchange-bot-sdk) with separate demo and production containers, and publishes agent-native documentation via llms.txt and per-page markdown with a GitBook ask-parameter query interface.
finops:
- has_sources: true
  method: derived
  name: EVEDEX Finops
  primary_unit: ''
  service_category: ''
  slug: evedex-finops
  template: true
image: https://static.evedex.com/images/opengraph/exchange.png
layout: provider
modified: '2026-09-17'
name: EVEDEX
nav: Providers
network: true
overview: 'EVEDEX publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 109 APIs, including ACL API, AI Strategy API, Aml API, and 106 more. Tagged areas include Cryptocurrency Exchange, DeFi, Decentralized Exchange, Derivatives, and Perpetual Futures.


  The EVEDEX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EVEDEX''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: EVEDEX Plans Pricing
  plan_count: 3
  slug: evedex-plans-pricing
- name: EVEDEX Price Estimates
  plan_count: 0
  slug: evedex-price-estimates
random_paper: 1
rate_limits:
- limit_count: 4
  name: EVEDEX Rate Limits
  slug: evedex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: EVEDEX API Rules
  rule_count: 49
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 12
  slug: evedex-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.96
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 91.6
      derived: 0
      marker_coverage: 36.4
      total: 107
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evedex/evedex-2026-09-02T145428.png
security:
- kind: authentication
  name: EVEDEX Authentication
  slug: evedex-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: EVEDEX Domain Security
  slug: evedex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate to EVEDEX with Sign-In with Ethereum
  slug: evedex-authenticate-siwe
  url: https://artifacts.apis.io/evedex/skills/evedex-authenticate-siwe.md
- name: Manage an EVEDEX position
  slug: evedex-manage-position
  url: https://artifacts.apis.io/evedex/skills/evedex-manage-position.md
- name: Place and cancel an EVEDEX order safely
  slug: evedex-place-and-cancel-order
  url: https://artifacts.apis.io/evedex/skills/evedex-place-and-cancel-order.md
- name: Read EVEDEX market data without credentials
  slug: evedex-read-market-data
  url: https://artifacts.apis.io/evedex/skills/evedex-read-market-data.md
slug: evedex
tags:
- Cryptocurrency Exchange
- DeFi
- Decentralized Exchange
- Derivatives
- Perpetual Futures
- Trading
- Market Data
- Blockchain
- Web3
- Arbitrum layer3
- Fintech
website: https://evedex.com/
---
