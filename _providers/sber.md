---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: Public API documentation for Sber services, listed on the Sber Developers portal.
  name: Sber API
  slug: sber-api-2
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Acceptance Advances API from Sber ID / SberCloud — 3 operation(s) for acceptance advances.
  name: Sber ID / SberCloud Acceptance Advances API
  phrasing_intents:
  - id: post_v1_acceptance_advances
    intent: Create a draft of an acceptance advance
    question: How do I start a new acceptance advance application?
  - id: get_v1_acceptance_advances_externalid
    intent: Get an acceptance advance application
    question: What details are in a ЗДА application?
  - id: get_v1_acceptance_advances_externalid_state
    intent: Check an acceptance advance application's status
    question: Has my ЗДА application been approved yet?
  phrasing_ops: 3
  slug: sber-acceptance-advances-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Auth API from Sber ID / SberCloud — 2 operation(s) for auth.
  name: Sber ID / SberCloud Auth API
  phrasing_intents:
  - id: post_auth_login
    intent: Exchange a transport token for an access token
    question: How do I trade a transport token for an API access token?
  - id: post_v1_auth_login
    intent: Log in with the v1 auth endpoint
    question: What does the v1 auth login endpoint do?
  phrasing_ops: 2
  slug: sber-auth-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Balance API from Sber ID / SberCloud — 1 operation(s) for balance.
  name: Sber ID / SberCloud Balance API
  phrasing_intents:
  - id: get_balance
    intent: Get my token balance
    question: How many tokens do I have left on my account?
  phrasing_ops: 1
  slug: sber-balance-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Client Info API from Sber ID / SberCloud — 1 operation(s) for client info.
  name: Sber ID / SberCloud Client Info API
  phrasing_intents:
  - id: get_v1_client_info
    intent: Get my client account information
    question: What is my client ID and account status in SberCloud?
  phrasing_ops: 1
  slug: sber-client-info-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Embeddings API from Sber ID / SberCloud — 1 operation(s) for embeddings.
  name: Sber ID / SberCloud Embeddings API
  phrasing_intents:
  - id: post_embeddings
    intent: Get a vector embedding for text
    question: How do I turn a piece of text into a vector embedding?
  phrasing_ops: 1
  slug: sber-embeddings-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Files API from Sber ID / SberCloud — 4 operation(s) for files.
  name: Sber ID / SberCloud Files API
  phrasing_intents:
  - id: get_files
    intent: List files in the storage
    question: Which files are available in my storage?
  - id: post_files
    intent: Upload a file to storage
    question: How do I upload a file to my storage?
  - id: get_files_fileId_content
    intent: Download a file's content
    question: How do I download the actual content of a stored file?
  - id: get_files_file
    intent: Get a file's metadata
    question: What metadata is stored for a particular file?
  - id: post_files_file_delete
    intent: Delete a file from storage
    question: How do I delete a file from my storage?
  phrasing_ops: 5
  slug: sber-files-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Generic Letters API from Sber ID / SberCloud — 1 operation(s) for generic letters.
  name: Sber ID / SberCloud Generic Letters API
  phrasing_intents:
  - id: get_v1_generic_letters_from_bank
    intent: List generic letters from the bank
    question: What generic letters has the bank sent me recently?
  phrasing_ops: 1
  slug: sber-generic-letters-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Ic API from Sber ID / SberCloud — 1 operation(s) for ic.
  name: Sber ID / SberCloud Ic API
  phrasing_intents:
  - id: post_ic_sso_api_v2_oauth_token
    intent: Get an access token for the SSO API
    question: How do I get an access token for the Sber ID SSO API?
  phrasing_ops: 1
  slug: sber-ic-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Models API from Sber ID / SberCloud — 2 operation(s) for models.
  name: Sber ID / SberCloud Models API
  phrasing_intents:
  - id: get_models
    intent: List legacy model IDs
    question: Which model IDs are available through the legacy /models endpoint?
  - id: get_v1_models
    intent: List model IDs via v1
    question: Which model IDs are available through the v1 API?
  phrasing_ops: 2
  slug: sber-models-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Oauth API from Sber ID / SberCloud — 2 operation(s) for oauth.
  name: Sber ID / SberCloud OAuth API
  phrasing_intents:
  - id: post_api_v2_oauth
    intent: Exchange a code for an access token
    question: How do I turn an authorization code into an access token?
  - id: post_v2_oauth_token
    intent: Refresh an access token
    question: How do I renew an expired access token?
  phrasing_ops: 2
  slug: sber-oauth-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Payment Requests API from Sber ID / SberCloud — 2 operation(s) for payment requests.
  name: Sber ID / SberCloud Payment Requests API
  phrasing_intents:
  - id: post_v1_payment_requests_outgoing
    intent: Create a payment request
    question: How do I send a payment request to a customer?
  - id: get_v1_payment_requests_outgoing_externalid_state
    intent: Check a payment request's state
    question: Has a payment request been paid yet?
  phrasing_ops: 2
  slug: sber-payment-requests-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Payments API from Sber ID / SberCloud — 5 operation(s) for payments.
  name: Sber ID / SberCloud Payments API
  phrasing_intents:
  - id: post_v1_payments_from_invoice
    intent: Create a draft payment order to my Sber account
    question: How do I draft a payment order to my own Sber account?
  - id: post_v1_payments_from_invoice_any
    intent: Create a draft payment order to any bank
    question: Can I draft a payment order to any bank, not just my own account?
  - id: post_v1_payments_from_invoice_budget
    intent: Create a draft payment order to the budget
    question: How do I draft a payment order to the budget?
  - id: get_v1_payments_externalid
    intent: Get a payment order
    question: How do I look up a payment order by its external ID?
  - id: get_v1_payments_externalid_state
    intent: Get the status of a ruble payment order
    question: Has my ruble payment order gone through?
  phrasing_ops: 5
  slug: sber-payments-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Placement API from Sber ID / SberCloud — 10 operation(s) for placement.
  name: Sber ID / SberCloud Placement API
  phrasing_intents:
  - id: get_v1_placement_commercialoffers
    intent: List commercial deposit offers
    question: What commercial deposit offers are available?
  - id: get_v1_placement_deposit
    intent: List my deposit applications
    question: Which deposit applications have I submitted?
  - id: get_v1_placement_deposit_application_externalid
    intent: Get a deposit application
    question: What are the details of a deposit application?
  - id: get_v1_placement_deposit_application_externalid_state
    intent: Check a deposit application's status
    question: Is my deposit application approved yet?
  - id: post_v1_placement_deposit_revoke
    intent: Create a deposit revocation
    question: How do I withdraw a deposit application?
  - id: get_v1_placement_deposit_revoke_externalid
    intent: Get a deposit revocation
    question: What are the details of a deposit revocation?
  - id: get_v1_placement_deposit_externalid
    intent: Get a deposit card
    question: What are the details of a specific deposit?
  - id: get_v1_placement_interest_rate
    intent: Get auto quotes for deposit interest rates
    question: What interest rates can I get on a deposit?
  phrasing_ops: 10
  slug: sber-placement-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Room API from Sber ID / SberCloud — 1 operation(s) for room.
  name: Sber ID / SberCloud Room API
  phrasing_intents:
  - id: post_v1_room_create
    intent: Create a room
    question: How do I create a new room?
  phrasing_ops: 1
  slug: sber-room-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Sber ID / SberCloud API API from Sber ID / SberCloud — 1 operation(s) for sber id / sbercloud api.
  name: Sber ID / SberCloud Sber ID / SberCloud API
  phrasing_intents:
  - id: get
    intent: Read the Sber ID root
    question: What does the Sber ID root endpoint return?
  phrasing_ops: 1
  slug: sber-sber-id-sbercloud-api-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Tokens API from Sber ID / SberCloud — 1 operation(s) for tokens.
  name: Sber ID / SberCloud Tokens API
  phrasing_intents:
  - id: post_tokens_count
    intent: Count the tokens issued
    question: How many tokens have been issued in total?
  phrasing_ops: 1
  slug: sber-tokens-api
- baseURL: https://api.sber.ru
  baseurl_source: declared
  description: The Chat Completions API from Sber ID / SberCloud — 2 operation(s) for chat completions.
  name: Sber ID / SberCloud Chat Completions API
  phrasing_intents:
  - id: post_chat_completions
    intent: Get a chat completion from the legacy endpoint
    question: How do I get a chat completion from the older /chat/completions endpoint?
  - id: post_v2_chat_completions
    intent: Get a chat completion with attachments and options
    question: Can I send files along with my chat messages in the v2 API?
  phrasing_ops: 2
  slug: sber-chat-completions-api
artifact_total: 34
asyncapis:
- description: 'This file originally contained HTML content from the Sber partners site. No AsyncAPI specification is published by the provider. The original document included numerous URLs such as: https://partners.'
  name: Sber ID AsyncAPI placeholder
  slug: partners_sber_ru_asyncapi
- description: 'This file originally contained HTML content from the Sber partners site. No AsyncAPI specification is published by the provider. The original document included numerous URLs such as: https://partners.'
  name: Sber ID AsyncAPI placeholder
  slug: partners_sber_ru_asyncapi
common:
- group: other
  href: https://artifacts.apis.io/sber/capabilities/sber-capability-edges.yml
  title: Sber ID / SberCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/sber-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sber/rules/sber-rules.yml
  title: ''
  type: Spectral
  url: rules/sber-rules.yml
- group: design
  href: https://artifacts.apis.io/sber/json-ld/sber-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sber-context.jsonld
- group: design
  href: https://artifacts.apis.io/sber/vocabulary/sber-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sber-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/sber/asyncapi/partners_sber_ru_asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/partners_sber_ru_asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/sber/asyncapi/partners_sber_ru_asyncapi.yaml
  title: ''
  type: AsyncAPI
  url: asyncapi/partners_sber_ru_asyncapi.yaml
- group: design
  href: https://artifacts.apis.io/sber/data-model/sber-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sber-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sber/changelog/sber-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sber-changelog.yml
- group: design
  href: https://artifacts.apis.io/sber/conformance/sber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sber-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sber/well-known/sber-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sber-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/sber/well-known/sber-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sber-api-security.txt
- group: agent
  href: https://artifacts.apis.io/sber/well-known/sber-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sber-well-known.yml
- group: other
  href: https://artifacts.apis.io/sber/hosts/sber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sber-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.sber.ru/docs/ru/policies/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sber.ru/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sber.ru/docs/ru/gigachat/individuals-quickstart
- group: auth
  href: https://artifacts.apis.io/sber/security/sber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sber.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.ru/docs
- group: operate
  title: ''
  type: Support
  url: https://cloud.ru/support
- group: company
  title: ''
  type: Blog
  url: https://cloud.ru/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.ru/documents/tariffs/index
- group: start
  title: ''
  type: SignUp
  url: https://console.cloud.ru/registration/
- group: other
  href: https://artifacts.apis.io/sber/privacy/sber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sber-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: The public developer documentation does not provide any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://cloud.ru/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Sber ID / SberCloud is the cloud computing and AI platform of Sberbank, offering a broad portfolio of IaaS and PaaS services such as virtual machines, managed Kubernetes, object storage, databases, and AI tools. Hosted on Tier III data centres in Russia, the platform complies with Russian federal regulations (152‑FZ, 187‑FZ) and provides SLA‑backed availability. It serves enterprises and developers through a public portal, documentation, pricing tables, and a self‑service console for registration and account management.
image: https://cloud.ru/og-image.png
json_schemas:
- name: GetModelsResponse
  property_count: 1
  slug: sber-get-models-response
- name: PostAuthLoginRequest
  property_count: 1
  slug: sber-post-auth-login-request
- name: PostChatCompletionsRequest
  property_count: 2
  slug: sber-post-chat-completions-request
- name: PostChatCompletionsResponse
  property_count: 2
  slug: sber-post-chat-completions-response
- name: PostEmbeddingsRequest
  property_count: 2
  slug: sber-post-embeddings-request
- name: PostFilesRequest
  property_count: 2
  slug: sber-post-files-request
- name: PostV1RoomCreateRequest
  property_count: 1
  slug: sber-post-v1-room-create-request
- name: PostV2ChatCompletionsRequest
  property_count: 5
  slug: sber-post-v2-chat-completions-request
jsonld:
- class_count: 14
  name: Sber Context
  property_count: 15
  slug: sber-context
layout: provider
modified: '2026-10-28'
name: Sber ID / SberCloud
nav: Providers
network: true
overview: 'Sber ID / SberCloud is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Acceptance Advances API, Auth API, Balance API, and 15 more. Tagged areas include Cloud, Infrastructure, Computing, Storage, and Russian.


  The Sber ID / SberCloud catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sber ID / SberCloud''s developer surface includes changelog, getting-started guide, documentation, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Sber ID / SberCloud Plans Pricing
  plan_count: 0
  slug: sber-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Sber ID / SberCloud Rate Limits
  slug: sber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Sber ID / SberCloud API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 1
  slug: sber-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.71
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 22.0
    contract_quality: 33.8
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 18
      marker_coverage: 100.0
      total: 18
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sber/sber-2026-11-03T142805.png
security:
- kind: authentication
  name: Sber ID / SberCloud Authentication
  slug: sber-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Sber ID / SberCloud Domain Security
  slug: sber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sber
tags:
- Cloud
- Infrastructure
- Computing
- Storage
- Russian
website: https://sber.ru/
---
