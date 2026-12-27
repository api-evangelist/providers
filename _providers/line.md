---
access_model:
  confidence: high
  label: Self-serve signup, free tier metered on messages sent
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - plans/line-plans-pricing.yml
  - authentication/line-authentication.yml
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 4
  name: LINE Agentic Access
  operation_count: 111
  slug: line-agentic-access
  summary_line: 111 operations · 52 acting · 4 human-in-the-loop
api_count: 9
apis:
- description: End-user authentication and authorization over OAuth 2.0 authorization code grant and OpenID Connect. Authorization runs at access.line.me; token, userinfo, revocation and JWKS endpoints are on api.li
  name: LINE Login v2.1
  slug: line-login-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The channel-access-token API from LINE — 8 operation(s) for channel-access-token.
  name: LINE Channel Access Token API
  phrasing_intents:
  - id: issueStatelessChannelToken
    intent: Issue a stateless channel access token
    question: How do I get a stateless channel access token that isn't capped by the active token limit?
  - id: getsAllValidChannelAccessTokenKeyIds
    intent: List valid channel access token key IDs
    question: Which key IDs belong to my currently valid v2.1 channel access tokens?
  - id: issueChannelTokenByJWT
    intent: Issue a v2.1 channel token with a JWT assertion
    question: How do I issue a channel access token with an expiration date I choose?
  - id: verifyChannelTokenByJWT
    intent: Verify a v2.1 channel access token
    question: Is my channel access token with a user-specified expiration still valid?
  - id: revokeChannelTokenByJWT
    intent: Revoke a v2.1 channel access token
    question: How do I revoke a v2.1 channel access token I issued with a JWT?
  - id: issueChannelToken
    intent: Issue a short-lived channel access token
    question: How can I get a short-lived channel access token from my channel ID and secret?
  - id: verifyChannelToken
    intent: Verify a short-lived or long-lived channel token
    question: Can I check if a short-lived or long-lived channel access token is still valid?
  - id: revokeChannelToken
    intent: Revoke a short-lived or long-lived channel token
    question: How do I revoke a short-lived or long-lived channel access token?
  phrasing_ops: 8
  slug: line-channel-access-token-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The dummy API from LINE — 1 operation(s) for dummy.
  name: LINE Dummy API
  phrasing_intents:
  - id: callback
    intent: Receive LINE webhook events at a callback
    question: What does a LINE webhook event payload sent to my bot look like?
  phrasing_ops: 1
  slug: line-dummy-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The insight API from LINE — 7 operation(s) for insight.
  name: LINE Insight API
  phrasing_intents:
  - id: getFriendsDemographics
    intent: Get friend demographics for an Official Account
    question: What are the age, gender and region breakdowns of my LINE Official Account's friends?
  - id: getNumberOfMessageDeliveries
    intent: Count messages delivered on a given day
    question: How many messages did my Official Account send in total on a specific day?
  - id: getNumberOfFollowers
    intent: Count followers as of a date
    question: How many users had added my Official Account as a friend by a certain date?
  - id: getMessageEvent
    intent: Get interaction stats for a broadcast or narrowcast
    question: How did users interact with a narrowcast or broadcast message I sent?
  - id: getStatisticsPerUnit
    intent: Get interaction stats for an aggregation unit
    question: How are users engaging with push and multicast messages I tagged with a custom aggregation unit?
  - id: getRichMenuInsightSummary
    intent: Summarize rich menu impressions and clicks
    question: How many impressions and area clicks did my rich menu get in total over a period?
  - id: getRichMenuInsightDaily
    intent: Get daily rich menu impressions and clicks
    question: Can I see my rich menu's impressions and clicks broken down day by day?
  phrasing_ops: 7
  slug: line-insight-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The liff API from LINE — 2 operation(s) for liff.
  name: LINE Liff API
  phrasing_intents:
  - id: addLIFFApp
    intent: Create a LIFF app on a channel
    question: How do I add a new LIFF app to my channel?
  - id: getAllLIFFApps
    intent: List all LIFF apps on a channel
    question: Which LIFF apps are added to my LINE channel?
  - id: updateLIFFApp
    intent: Update an existing LIFF app's settings
    question: How do I change the endpoint URL of a LIFF app I already created?
  - id: deleteLIFFApp
    intent: Delete a LIFF app from a channel
    question: How do I remove a LIFF app from my channel?
  phrasing_ops: 4
  slug: line-liff-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The line-module API from LINE — 4 operation(s) for line-module.
  name: LINE Module API
  phrasing_intents:
  - id: detachModule
    intent: Detach a module channel from an Official Account
    question: How do I detach my module channel from a LINE Official Account?
  - id: acquireChatControl
    intent: Take chat control for a module channel
    question: How can a standby module channel take over chat control of a conversation?
  - id: releaseChatControl
    intent: Release chat control back to the Primary Channel
    question: How do I hand chat control back to the Primary Channel?
  - id: getModules
    intent: List bots with attached module channels
    question: Which LINE Official Accounts have my module channel attached?
  phrasing_ops: 4
  slug: line-line-module-api
- baseURL: https://manager.line.biz
  baseurl_source: contract
  description: The line-module-attach API from LINE — 1 operation(s) for line-module-attach.
  name: LINE Module Attach API
  phrasing_intents:
  - id: attachModule
    intent: Attach a module channel to an Official Account
    question: How do I attach my module channel to a LINE Official Account after authorization?
  phrasing_ops: 1
  slug: line-line-module-attach-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The manage-audience API from LINE — 8 operation(s) for manage-audience.
  name: LINE Manage Audience API
  phrasing_intents:
  - id: createAudienceGroup
    intent: Create an audience from a JSON list of user IDs
    question: How do I create a new audience from a list of user IDs sent as JSON?
  - id: addAudienceToAudienceGroup
    intent: Add user IDs to an existing audience via JSON
    question: How do I add more user IDs to an audience I already created, sending them as JSON?
  - id: createClickBasedAudienceGroup
    intent: Create a click-based retargeting audience
    question: Can I build an audience of users who clicked a link in a message I sent?
  - id: createImpBasedAudienceGroup
    intent: Create an impression-based retargeting audience
    question: How can I target users who opened a message I sent?
  - id: updateAudienceGroupDescription
    intent: Rename an audience
    question: How do I rename an existing audience?
  - id: deleteAudienceGroup
    intent: Delete an audience
    question: How do I delete an audience I no longer need?
  - id: getAudienceData
    intent: Get details of one of my audiences
    question: What's the status and size of one of the audiences in my channel?
  - id: getAudienceGroups
    intent: List and search my audiences
    question: Which audiences does my channel have, and can I filter them by status?
  phrasing_ops: 10
  slug: line-manage-audience-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The manage-audience-blob API from LINE — 1 operation(s) for manage-audience-blob.
  name: LINE Manage Audience Blob API
  phrasing_intents:
  - id: createAudienceForUploadingUserIds
    intent: Create an audience from a file of user IDs
    question: How do I create a new audience by uploading a file of user IDs?
  - id: addUserIdsToAudience
    intent: Add user IDs to an audience from a file
    question: How do I upload a file of more user IDs into an audience I already created?
  phrasing_ops: 2
  slug: line-manage-audience-blob-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The messaging-api API from LINE — 61 operation(s) for messaging-api.
  name: LINE Messaging API
  phrasing_intents:
  - id: getWebhookEndpoint
    intent: Get the bot's webhook endpoint settings
    question: What webhook URL is my LINE bot currently set to?
  - id: setWebhookEndpoint
    intent: Set the bot's webhook endpoint URL
    question: How do I change the webhook URL my bot receives events on?
  - id: testWebhookEndpoint
    intent: Send a test event to a webhook endpoint
    question: Can I check that my webhook server responds correctly before going live?
  - id: replyMessage
    intent: Reply to a user's event with messages
    question: How do I answer a message a user just sent to my bot?
  - id: pushMessage
    intent: Push a message to one user, group or chat
    question: Can my bot message a single user or group whenever it wants, without a reply token?
  - id: multicast
    intent: Send the same message to a list of user IDs
    question: Can I send one message to several specific user IDs in a single call?
  - id: narrowcast
    intent: Send a message to a filtered audience segment
    question: How do I send a message only to friends matching demographics or an audience?
  - id: getNarrowcastProgress
    intent: Check the progress of a narrowcast send
    question: Has my narrowcast message finished sending yet?
  phrasing_ops: 68
  slug: line-messaging-api-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The messaging-api-blob API from LINE — 4 operation(s) for messaging-api-blob.
  name: LINE Messaging API Blob API
  phrasing_intents:
  - id: getMessageContent
    intent: Download media a user sent
    question: How do I download the image, video or audio a user sent to my bot?
  - id: getMessageContentPreview
    intent: Get a preview image of a sent image or video
    question: Can I get a thumbnail preview of an image or video a user sent?
  - id: getMessageContentTranscodingByMessageId
    intent: Check if a video or audio is ready to download
    question: Is the video or audio a user sent ready to download yet?
  - id: getRichMenuImage
    intent: Download a rich menu image
    question: How do I download the image attached to a rich menu?
  - id: setRichMenuImage
    intent: Upload a rich menu image
    question: How do I upload the image for a rich menu I created?
  phrasing_ops: 5
  slug: line-messaging-api-blob-api
- baseURL: https://api.line.me
  baseurl_source: declared
  description: The shop API from LINE — 1 operation(s) for shop.
  name: LINE Shop API
  phrasing_intents:
  - id: missionStickerV3
    intent: Send a mission sticker to a user
    question: How do I send a mission sticker to a LINE user?
  phrasing_ops: 1
  slug: line-shop-api
artifact_total: 33
asyncapis:
- description: 'AsyncAPI description of the webhook event surface published by the LINE Messaging API to bot servers. The Messaging API delivers webhook events as HTTPS POST requests to the configured webhook URL of '
  name: LINE Messaging Webhook Event Surface
  slug: line-messaging-webhook
collections:
- collection_type: open
  name: LINE Messaging Channel API
  slug: open-line-channel-api
- collection_type: open
  name: LINE Messaging Channel Info API
  slug: open-line-info-api
- collection_type: open
  name: LINE Messaging Channel Message API
  slug: open-line-message-api
- collection_type: open
  name: LINE Messaging Channel Profile API
  slug: open-line-profile-api
- collection_type: open
  name: LINE Messaging API
  slug: open-line
common:
- group: other
  href: https://artifacts.apis.io/line/capabilities/line-capability-edges.yml
  title: LINE Business Capability Map
  type: CapabilityMap
  url: capabilities/line-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-messaging-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-messaging-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-webhook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-webhook-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-channel-access-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-channel-access-token-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-insight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-insight-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-manage-audience-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-manage-audience-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-liff-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-liff-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-module-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-module-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-module-attach-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-module-attach-overlay.yaml
- group: other
  href: https://artifacts.apis.io/line/overlays/line-shop-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/line-shop-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/line/agentic-access/line-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/line-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/line/security/line-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/line-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/line/security/line-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/line-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/line/security/line-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/line-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/line/authentication/line-authentication.yml
  title: ''
  type: Authentication
  url: authentication/line-authentication.yml
- group: auth
  href: https://artifacts.apis.io/line/scopes/line-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/line-scopes.yml
- group: build
  href: https://artifacts.apis.io/line/packages/line-packages.yml
  title: ''
  type: Packages
  url: packages/line-packages.yml
- group: build
  href: https://artifacts.apis.io/line/packages/line-packages.yml
  title: ''
  type: SDKs
  url: packages/line-packages.yml
- group: build
  href: https://artifacts.apis.io/line/cli/line-cli.yml
  title: ''
  type: CLI
  url: cli/line-cli.yml
- group: design
  href: https://artifacts.apis.io/line/components/line-components.yml
  title: ''
  type: Components
  url: components/line-components.yml
- group: start
  href: https://artifacts.apis.io/line/sandbox/line-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/line-sandbox.yml
- group: design
  href: https://artifacts.apis.io/line/conventions/line-conventions.yml
  title: ''
  type: Conventions
  url: conventions/line-conventions.yml
- group: design
  href: https://artifacts.apis.io/line/conventions/line-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/line-conventions.yml
- group: design
  href: https://artifacts.apis.io/line/errors/line-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/line-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/line/rate-limits/line-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/line-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/line/plans/line-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/line-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/line/lifecycle/line-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/line-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.line-status.info/
- group: operate
  href: https://artifacts.apis.io/line/lifecycle/line-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/line-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/line/changelog/line-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/line-changelog.yml
- group: design
  href: https://artifacts.apis.io/line/conformance/line-conformance.yml
  title: ''
  type: Conformance
  url: conformance/line-conformance.yml
- group: design
  href: https://artifacts.apis.io/line/data-model/line-data-model.yml
  title: ''
  type: DataModel
  url: data-model/line-data-model.yml
- group: agent
  href: https://artifacts.apis.io/line/well-known/line-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/line-well-known.yml
- group: auth
  href: https://artifacts.apis.io/line/well-known/line-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/line-security.txt
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/line/line-bot-mcp-server
- group: agent
  href: https://artifacts.apis.io/line/mcp/line-mcp.yml
  title: MCP Server manifest
  type: MCPServer
  url: mcp/line-mcp.yml
- group: build
  href: https://artifacts.apis.io/line/mcp/line-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/line-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/line/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/line/llms/line-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/line-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.line.biz/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linecorp
- group: company
  title: ''
  type: Website
  url: https://line.me
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.line.biz/en/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.line.biz/en/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.line.biz/en/reference/messaging-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.line.biz/en/docs/messaging-api/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://developers.line.biz/en/faq/
- group: company
  title: ''
  type: Blog
  url: https://techblog.lycorp.co.jp/en/
- group: docs
  title: ''
  type: OpenAPI Repository
  url: https://github.com/line/line-openapi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/line
- group: start
  title: ''
  type: SignUp
  url: https://developers.line.biz/console/
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.line.biz/en/docs/messaging-api/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.line.biz/en/terms-and-policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lycorp.co.jp/en/company/privacypolicy/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/line/line-openapi/blob/fa5577c9ea874d2dbd8fadc85a4cb3a1b29d8cbe/.spectral.yaml
- group: other
  href: https://artifacts.apis.io/line/privacy/line-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/line-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/line/flutter_line_sdk
created: '2026-05-11'
description: LINE is a Japan-based messaging platform operated by LY Corporation, with over 200 million monthly active users across Japan, Taiwan, Thailand and Indonesia, offering messaging, payments, news and a broad ecosystem of services. The LINE Developers platform exposes public APIs for building chatbots and Official Accounts (Messaging API), issuing and rotating credentials (Channel Access Token API), reading delivery and audience analytics (Insight API), building marketing audiences (Manage Audience API), running web apps inside the LINE client (LIFF), and social login via LINE Login v2.1 over OAuth 2.0 and OpenID Connect. LINE publishes nine first-party OpenAPI documents covering 111 operations at github.com/line/line-openapi and generates all six official server SDKs from them. Server API calls authenticate with a channel access token presented as an HTTP Bearer credential and scoped to a single LINE channel.
finops:
- has_sources: true
  method: derived
  name: LINE Finops
  primary_unit: messages
  service_category: ''
  slug: line-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/line.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: LINE
nav: Providers
network: true
overview: 'LINE publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Channel Access Token API, Dummy API, Insight API, and 9 more. Tagged areas include Messaging, Chatbots, Social Login, Mini Apps, and Marketing.


  The LINE catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  LINE''s developer surface includes authentication, CLI, sandbox, changelog, documentation, API reference, getting-started guide, and 50 more developer resources.'
plans:
- name: LINE Plans Pricing
  plan_count: 3
  slug: line-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 10
  name: LINE Rate Limits
  slug: line-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: LINE — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 2
  slug: line-asyncapi-spectral-rules
- authorship: provider
  effective_rule_count: 41
  extends:
  - '@ibm-cloud/openapi-ruleset'
  - spectral:oas
  name: LINE — line openapi rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: line-line-openapi-spectral-rules
scopes:
- name: LINE Scopes
  scope_count: 3
  slug: line-scopes
  summary_line: 3 scopes · authorization_code
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.35
      facet: regulatory
      mean: 17.9
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.48
  coverage:
    artifact_dirs: 38
    catalog_earned: 75.0
    catalog_earned_first_party: 32.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 42.4
    contract_quality: 57.3
    developer_ergonomics: 80.8
    discoverability: 76.7
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 18.2
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/line/line-2026-06-20T184539.png
security:
- kind: authentication
  name: LINE Authentication
  slug: line-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: LINE Domain Security
  slug: line-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LINE Vulnerability Disclosure
  slug: line-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: line-issue-channel-access-token
  slug: line-issue-channel-access-token
  url: https://artifacts.apis.io/line/skills/line-issue-channel-access-token.md
- name: line-narrowcast-to-audience
  slug: line-narrowcast-to-audience
  url: https://artifacts.apis.io/line/skills/line-narrowcast-to-audience.md
- name: line-push-message-idempotently
  slug: line-push-message-idempotently
  url: https://artifacts.apis.io/line/skills/line-push-message-idempotently.md
- name: line-reply-to-webhook-event
  slug: line-reply-to-webhook-event
  url: https://artifacts.apis.io/line/skills/line-reply-to-webhook-event.md
slug: line
tags:
- Messaging
- Chatbots
- Social Login
- Mini Apps
- Marketing
- Webhook
- OpenID Connect
- Audiences
- Analytics
- Japan
website: https://line.me
---
