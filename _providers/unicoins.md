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
    cli: na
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unicoin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Unicoin API
  slug: unicoins-api
artifact_total: 13
asyncapis:
- description: ''
  name: Unicoins Webhooks
  slug: unicoins-webhooks
common:
- group: design
  href: https://artifacts.apis.io/unicoins/rules/unicoins-rules.yml
  title: ''
  type: Spectral
  url: rules/unicoins-rules.yml
- group: design
  href: https://artifacts.apis.io/unicoins/json-ld/unicoins-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unicoins-context.jsonld
- group: design
  href: https://artifacts.apis.io/unicoins/vocabulary/unicoins-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unicoins-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unicoins/asyncapi/unicoins-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unicoins-webhooks.yml
- group: design
  href: https://artifacts.apis.io/unicoins/data-model/unicoins-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unicoins-data-model.yml
- group: design
  href: https://artifacts.apis.io/unicoins/conformance/unicoins-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unicoins-conformance.yml
- group: other
  href: https://artifacts.apis.io/unicoins/hosts/unicoins-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unicoins-hosts.yml
- group: other
  href: https://artifacts.apis.io/unicoins/vendors/unicoins-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unicoins-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/unicoins/security/unicoins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unicoins-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unicoin.com/
- group: company
  title: ''
  type: AboutUs
  url: https://unicoin.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://unicoin.com/news
- group: operate
  title: ''
  type: Support
  url: https://unicoins.zendesk.com/hc/en-us/sections/4593664103581-FAQ
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unicoin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unicoin.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unicoins/
- group: other
  title: ''
  type: X
  url: https://x.com/Unicoin_News
coverage:
  checked: '2026-12-24'
  detail: unicoin.com (448KB homepage, sitemap) names no API, developer docs or SDK, llms.txt is 404, dashboard.unicoin.com is a 403 customer app, and the only machine surfaces seen (unicoins.zendesk.com MCP 401, developer.zendesk.com) are Zendesk vendor products, not a Unicoin API.
  evidence:
  - status: 200
    url: https://unicoin.com/
  - status: 404
    url: https://unicoin.com/llms.txt
  - status: 403
    url: https://dashboard.unicoin.com/
  - status: 401
    url: https://unicoins.zendesk.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Unicoin (unicoin.com, listed on Nasdaq Private Market as Unicoins) is a US-based cryptocurrency company. Launched in 2022 as an asset-backed, Made-in-the-USA alternative to Bitcoin, the Unicoin token (UNCN, an Ethereum ERC-20) was repositioned in 2026 as ''The Smart Coin for Smart People'': the network token of SafeBets, a prediction platform where users earn rewards through Proof of Intelligence without staking capital. Its ecosystem includes Unicorn Hunters, SheWorks! and TransparentBusiness. No public developer API or documentation was found on its site.'
image: https://unicoin.com/images/main/ogimage.png
json_schemas:
- name: GetApiV2ChatRolesResponse
  property_count: 6
  slug: unicoins-get-api-v2-chat-roles-response
- name: GetV2TagsResponse
  property_count: 2
  slug: unicoins-get-v2-tags-response
- name: PostApiV2ChatChatsRequest
  property_count: 5
  slug: unicoins-post-api-v2-chat-chats-request
- name: PostApiV2ChatChatsResponse
  property_count: 12
  slug: unicoins-post-api-v2-chat-chats-response
- name: PostApiV2ChatRolesResponse
  property_count: 6
  slug: unicoins-post-api-v2-chat-roles-response
- name: PutApiV2ChatGoalsGoalidResponse
  property_count: 7
  slug: unicoins-put-api-v2-chat-goals-goalid-response
jsonld:
- class_count: 21
  name: Unicoins Context
  property_count: 32
  slug: unicoins-context
layout: provider
modified: '2026-12-24'
name: Unicoin
nav: Providers
network: true
overview: 'Unicoin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Digital Assets, and Tokens.


  The Unicoin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Unicoin''s developer surface includes getting-started guide, documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 0
  name: Unicoin Rate Limits
  slug: unicoins-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Unicoin API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: unicoins-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 26.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Unicoin Authentication
  slug: unicoins-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Unicoin Domain Security
  slug: unicoins-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unicoins
tags:
- Company
- Cryptocurrency
- Blockchain
- Digital Assets
- Tokens
- Prediction Markets
- Fintech
website: https://unicoin.com/
---
