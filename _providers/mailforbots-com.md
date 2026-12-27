---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for managing AI agent inboxes, sending and receiving email, and webhook integration.
  name: Mail for Bots API
  slug: mail-for-bots-api
- description: 'Mail for Bots API as documented publicly: 154 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Mail for Bots API
  slug: mailforbots-com-api
artifact_total: 17
asyncapis:
- description: ''
  name: Mailforbots Com Webhooks
  slug: mailforbots-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/mailforbots-com/rate-limits/mailforbots-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailforbots-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailforbots-com/plans/mailforbots-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailforbots-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailforbots-com/rules/mailforbots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailforbots-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailforbots-com/json-ld/mailforbots-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailforbots-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailforbots-com/vocabulary/mailforbots-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailforbots-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailforbots-com/asyncapi/mailforbots-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailforbots-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailforbots-com/data-model/mailforbots-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailforbots-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://mailforbots.com/acceptable-use
- group: auth
  href: https://artifacts.apis.io/mailforbots-com/authentication/mailforbots-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailforbots-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailforbots-com/conformance/mailforbots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailforbots-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailforbots-com/llms/mailforbots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailforbots-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailforbots-com/mcp/mailforbots-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailforbots-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mailforbots-com/well-known/mailforbots-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailforbots-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mailforbots-com/well-known/mailforbots-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailforbots-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailforbots-com/hosts/mailforbots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailforbots-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailforbots.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailforbots.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mailforbots.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mailforbots.com/docs
- group: company
  title: ''
  type: Blog
  url: https://mailforbots.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mailforbots.com/blog/cursor-codex-gemini-email-mcp-setup
- group: auth
  href: https://artifacts.apis.io/mailforbots-com/security/mailforbots-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailforbots-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailforbots-com/security/mailforbots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailforbots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailforbots.com/
coverage:
  checked: '2026-11-17'
  detail: Docs are public but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://mailforbots.com/openapi.json
  - status: 200
    url: https://mailforbots.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Mail for Bots provides email inboxes tailored for AI agents and assistants, enabling them to sign up for services, handle password resets, and manage communications without using a personal inbox. The platform offers a REST API and MCP server for developers to integrate email testing and automation into AI workflows, with free and paid plans supporting multiple inboxes, high send limits, and custom domains.
image: https://mailforbots.com/og.png
json_schemas:
- name: GetMeResponse
  property_count: 9
  slug: mailforbots-com-get-me-response
- name: PatchDraftsIdRequest
  property_count: 10
  slug: mailforbots-com-patch-drafts-id-request
- name: PostDraftsRequest
  property_count: 10
  slug: mailforbots-com-post-drafts-request
- name: PostKeysRequest
  property_count: 3
  slug: mailforbots-com-post-keys-request
- name: PostKeysResponse
  property_count: 5
  slug: mailforbots-com-post-keys-response
- name: PostSendRequest
  property_count: 8
  slug: mailforbots-com-post-send-request
jsonld:
- class_count: 62
  name: Mailforbots Com Context
  property_count: 56
  slug: mailforbots-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mailforbots.com requiring an API key.
  name: Mail for Bots MCP Server
  slug: mailforbots-com-mcp-yml
modified: '2026-11-17'
name: Mail for Bots
nav: Providers
network: true
overview: 'Mail for Bots is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Automation, and Software-as-a-Service.


  The Mail for Bots catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mail for Bots'' developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 19 more developer resources.'
plans:
- name: Mail for Bots Plans Pricing
  plan_count: 2
  slug: mailforbots-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 10
  name: Mail for Bots Rate Limits
  slug: mailforbots-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Mail for Bots API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: mailforbots-com-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 41.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 36.1
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailforbots-com/mailforbots-com-2026-12-08T225800.png
security:
- kind: authentication
  name: Mail for Bots Authentication
  slug: mailforbots-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mail for Bots Domain Security
  slug: mailforbots-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mail for Bots Vulnerability Disclosure
  slug: mailforbots-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mailforbots-com
tags:
- Email
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://mailforbots.com/
---
