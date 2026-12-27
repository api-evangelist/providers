---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 4
  name: Blink Agentic Access
  operation_count: 51
  slug: joinblink-com-agentic-access
  summary_line: 51 operations · 30 acting · 4 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.joinblink.com/api/platform
  baseurl_source: declared
  description: Grant and revoke access to a chat. Access is permission to be in a chat, distinct from membership of it.
  name: Blink Access API
  phrasing_intents:
  - id: listGrants
    intent: List who has been granted access to a chat
    question: Which users and apps have been explicitly granted access to a chat?
  - id: grantAccess
    intent: Grant a user or app access to a chat
    question: How do I add a user to a chat?
  - id: revokeAppAccess
    intent: Revoke an app's access to a chat
    question: How do I stop an app from being in a chat?
  - id: revokeUserAccess
    intent: Revoke a user's access to a chat
    question: How do I remove a user from a chat?
  phrasing_ops: 4
  slug: joinblink-com-access-api
- baseURL: https://api.joinblink.com/api/platform
  baseurl_source: declared
  description: Create, read, update and delete chats.
  name: Blink Chats API
  phrasing_intents:
  - id: createChat
    intent: Create a private chat
    question: How do I create a private chat between a set of members?
  - id: listChatInbox
    intent: List my chats and previews
    question: What chats do I have in my inbox?
  - id: getChat
    intent: Look up a chat
    question: How do I see the full details of one chat?
  - id: updateChat
    intent: Rename or re-describe a chat
    question: How do I rename a chat?
  - id: deleteChat
    intent: Delete a chat
    question: How do I delete a chat and its messages?
  phrasing_ops: 5
  slug: joinblink-com-chats-api
- baseURL: https://api.joinblink.com/v2
  baseurl_source: declared
  description: The Feed API from Blink — 6 operation(s) for feed.
  name: Blink Feed API
  phrasing_intents:
  - id: get-feed-event-categories
    intent: List feed event categories
    question: What categories can I post feed events into?
  - id: get-feed-event-id-by-external-id
    intent: Look up a feed event's id by external id
    question: How do I find the feed event id for an event I sent with a given external id?
  - id: send-feed-event
    intent: Post a feed event to users
    question: How do I post a card to people's feeds?
  - id: update-feed-event
    intent: Edit a feed event
    question: How do I edit a feed event I already posted?
  - id: archive-feed-event
    intent: Dismiss a feed event for everyone
    question: How do I dismiss a feed event for all recipients?
  - id: archive-feed-event-for-user
    intent: Dismiss a feed event for one user
    question: How do I hide a feed event from one recipient?
  phrasing_ops: 6
  slug: joinblink-com-feed-api
- baseURL: https://api.joinblink.com/v2
  baseurl_source: declared
  description: The Forms API from Blink — 2 operation(s) for forms.
  name: Blink Forms API
  phrasing_intents:
  - id: get-forms
    intent: List forms
    question: What forms have I created in blink?
  - id: form-submissions
    intent: List a form's submissions
    question: Which users submitted to a particular form?
  phrasing_ops: 2
  slug: joinblink-com-forms-api
- baseURL: https://api.joinblink.com/scim
  baseurl_source: declared
  description: The Group API from Blink — 2 operation(s) for group.
  name: Blink Group API
  phrasing_intents:
  - id: searchGroupViaGet
    intent: List groups
    question: Which groups exist in Blink?
  - id: createGroup
    intent: Create a group
    question: How do I create a new group?
  - id: getGroupById
    intent: Get a group
    question: What are the details of a group?
  - id: replaceGroup
    intent: Replace a group
    question: How do I fully replace a group's details?
  - id: groupUser
    intent: Patch a group
    question: How do I add a single member to a group?
  - id: deleteGroup
    intent: Disable a group
    question: How do I disable a group?
  phrasing_ops: 6
  slug: joinblink-com-group-api
- baseURL: https://api.joinblink.com/v2
  baseurl_source: declared
  description: The Linked Account API from Blink — 1 operation(s) for linked account.
  name: Blink Linked Account API
  phrasing_intents:
  - id: get-linked-account
    intent: Get a linked account
    question: How do I look up a linked account by its ID?
  phrasing_ops: 1
  slug: joinblink-com-linked-account-api
- baseURL: https://api.joinblink.com/v2
  baseurl_source: declared
  description: The Linked Accounts API from Blink — 1 operation(s) for linked accounts.
  name: Blink Linked Accounts API
  phrasing_intents:
  - id: get-linked-accounts
    intent: List linked accounts
    question: Which linked accounts have I added for this integration?
  phrasing_ops: 1
  slug: joinblink-com-linked-accounts-api
- baseURL: https://api.joinblink.com/api/platform
  baseurl_source: declared
  description: Manage the users and apps that are in a chat — joining, leaving, removing and roles.
  name: Blink Members API
  phrasing_intents:
  - id: listMembers
    intent: List the members of a chat
    question: Who is in a chat right now, and how do they have access?
  - id: updateAppMemberRole
    intent: Make an app an admin of a chat
    question: Can I promote an app to administrator of a chat?
  - id: removeAppMember
    intent: Remove an app from a chat
    question: How do I stop an app from being in a chat without revoking its access?
  - id: getMyMembership
    intent: Get my own membership of a chat
    question: What role do I have in a chat, and have I joined it?
  - id: updateUserMemberRole
    intent: Make a user an admin of a chat
    question: Can I make a user an administrator of a chat?
  - id: removeUserMember
    intent: Remove a user from a chat
    question: How do I take a user out of a chat without revoking their access?
  - id: joinChat
    intent: Join a chat I have access to
    question: How do I rejoin a chat I left?
  - id: leaveChat
    intent: Leave a chat while keeping access
    question: How do I leave a chat but still keep access to it?
  phrasing_ops: 8
  slug: joinblink-com-members-api
- baseURL: https://api.joinblink.com/api/platform
  baseurl_source: declared
  description: Send, read, edit and delete messages within a chat.
  name: Blink Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in a chat
    question: How do I read the messages in a chat from newest to oldest?
  - id: sendMessage
    intent: Send a message into a chat
    question: How do I post a message into a chat on behalf of my app?
  - id: getMessage
    intent: Look up a chat message
    question: How do I fetch one message from a chat by its ID?
  - id: updateMessage
    intent: Edit a chat message
    question: How do I edit the text of a message I already sent in a chat?
  - id: deleteMessage
    intent: Delete a chat message
    question: How do I clear a message from a chat without deleting the chat itself?
  - id: getMessagePermalink
    intent: Get a durable link to a chat message
    question: How do I get a shareable link to a message in a chat?
  phrasing_ops: 6
  slug: joinblink-com-messages-api
- baseURL: https://api.joinblink.com/v2
  baseurl_source: declared
  description: The User API from Blink — 6 operation(s) for user.
  name: Blink User API
  phrasing_intents:
  - id: get-users
    intent: List users in the organisation
    question: Which employees are set up in the organisation?
  - id: delete-user-linked-account
    intent: Remove a linked account from a user
    question: How do I unlink a connected account from a user?
  - id: add-user-linked-account
    intent: Link an account to a user
    question: How do I connect a user's account to an external service?
  - id: get-user-linked-accounts
    intent: List a user's linked accounts
    question: Which connected accounts does a user have?
  - id: update-user-linked-account
    intent: Update a user's linked account
    question: Can I rotate the access token on a user's linked account?
  - id: searchViaGet
    intent: Search users by filter
    question: Can I find a user by their employee number?
  - id: createUser
    intent: Create a user
    question: How do I provision a new employee as a user?
  - id: getUserById
    intent: Get a user by ID
    question: What are the details of a user with a given ID?
  phrasing_ops: 11
  slug: joinblink-com-user-api
- baseURL: https://api.joinblink.com/scim
  baseurl_source: declared
  description: The Service Provider Config API from Blink — 1 operation(s) for service provider config.
  name: Blink Service Provider Config API
  phrasing_intents:
  - id: getServiceProviderConfig
    intent: Get the SCIM service provider config
    question: What SCIM capabilities does the service provider advertise?
  phrasing_ops: 1
  slug: joinblink-com-service-provider-config-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/joinblink-com/capabilities/joinblink-com-capability-edges.yml
  title: Blink Business Capability Map
  type: CapabilityMap
  url: capabilities/joinblink-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/joinblink-com/agentic-access/joinblink-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/joinblink-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/joinblink-com/rate-limits/joinblink-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joinblink-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/joinblink-com/plans/joinblink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joinblink-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/joinblink-com/rules/joinblink-com-rules.yml
  title: ''
  type: Spectral
  url: rules/joinblink-com-rules.yml
- group: design
  href: https://artifacts.apis.io/joinblink-com/json-ld/joinblink-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/joinblink-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/joinblink-com/vocabulary/joinblink-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/joinblink-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/joinblink-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/joinblink-com/data-model/joinblink-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/joinblink-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/joinblink-com/authentication/joinblink-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joinblink-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/joinblink-com/errors/joinblink-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/joinblink-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/joinblink-com/conformance/joinblink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joinblink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/joinblink-com/llms/joinblink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joinblink-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/joinblink-com/well-known/joinblink-com-helpdesk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joinblink-com-helpdesk-security.txt
- group: auth
  href: https://artifacts.apis.io/joinblink-com/well-known/joinblink-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joinblink-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/joinblink-com/well-known/joinblink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joinblink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/joinblink-com/hosts/joinblink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinblink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joinblink-com/vendors/joinblink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinblink-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinblink.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.joinblink.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinblink.com/
- group: auth
  title: ''
  type: Security
  url: https://www.joinblink.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinblink.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinblink.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.joinblink.com/press
- group: start
  title: ''
  type: Login
  url: https://app.joinblink.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://developer.joinblink.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.joinblink.com/docs/creating-an-integration
- group: docs
  title: ''
  type: Documentation
  url: https://developer.joinblink.com/
- group: auth
  href: https://artifacts.apis.io/joinblink-com/security/joinblink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinblink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinblink.com/
- group: commercial
  href: https://artifacts.apis.io/joinblink-com/terms/joinblink-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joinblink-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joinblink-com/privacy/joinblink-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joinblink-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joinblink-com/eligibility/joinblink-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joinblink-com-eligibility.yml
created: '2026-10-28'
description: 'Blink is an employee communication app for frontline workers — the 200,000+ people in retail, hospitality, healthcare, logistics, and aviation who don''t sit at a desk, don''t have a company email, and aren''t issued a company device. Blink is a digital front door: consumer‑grade, real‑time, two‑way communication that actually reaches your people, plus everything they need to get work done in one tap, from day one to day 1,000. Across 350+ customers implemented since 2019, Blink achieves 87% adoption against an 80% target, 97%+ CSAT, and 99% year‑on‑year retention.'
finops:
- has_sources: true
  method: derived
  name: Blink Finops
  primary_unit: seat
  service_category: ''
  slug: joinblink-com-finops
  template: false
image: https://cdn.prod.website-files.com/673646818ea715450da97028/67f426b35db49131f6dfa79f_blink-preview%20(1).png
jsonld:
- class_count: 66
  name: Joinblink Com Context
  property_count: 93
  slug: joinblink-com-context
layout: provider
modified: '2026-10-28'
name: Blink
nav: Providers
network: true
overview: 'Blink publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Access API, Chats API, Feed API, and 8 more. Tagged areas include Company, Employee Experience, Mobile First, Frontline Workers, and Communications.


  The Blink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blink''s developer surface includes authentication, support, pricing, API reference, getting-started guide, documentation, and 28 more developer resources.'
plans:
- name: Blink Plans Pricing
  plan_count: 3
  slug: joinblink-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Blink Rate Limits
  slug: joinblink-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Blink API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: joinblink-com-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.81
  coverage:
    artifact_dirs: 32
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 32.0
    discoverability: 91.1
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/joinblink-com/joinblink-com-2026-11-03T134215.png
security:
- kind: authentication
  name: Blink Authentication
  slug: joinblink-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Blink Domain Security
  slug: joinblink-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: joinblink-com-create-and-get-user
  slug: joinblink-com-create-and-get-user
  url: https://artifacts.apis.io/joinblink-com/skills/joinblink-com-create-and-get-user.md
- name: joinblink-com-join-and-list-members
  slug: joinblink-com-join-and-list-members
  url: https://artifacts.apis.io/joinblink-com/skills/joinblink-com-join-and-list-members.md
- name: joinblink-com-manage-access
  slug: joinblink-com-manage-access
  url: https://artifacts.apis.io/joinblink-com/skills/joinblink-com-manage-access.md
- name: joinblink-com-manage-chat
  slug: joinblink-com-manage-chat
  url: https://artifacts.apis.io/joinblink-com/skills/joinblink-com-manage-chat.md
- name: joinblink-com-send-and-list-messages
  slug: joinblink-com-send-and-list-messages
  url: https://artifacts.apis.io/joinblink-com/skills/joinblink-com-send-and-list-messages.md
slug: joinblink-com
tags:
- Company
- Employee Experience
- Mobile First
- Frontline Workers
- Communications
website: https://www.joinblink.com/
---
