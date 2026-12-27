---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Productsup Agentic Access
  operation_count: 33
  slug: productsup-agentic-access
  summary_line: 33 operations · 18 acting
api_count: 1
apis:
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: Batch endpoints
  name: Productsup Batches API
  slug: productsup-batches-api
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: Consumer offset management endpoints
  name: Productsup Consumer Offsets API
  slug: productsup-consumer-offsets-api
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: Items endpoints
  name: Productsup Items API
  slug: productsup-items-api
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: Products endpoints
  name: Productsup Products API
  slug: productsup-products-api
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: The Root endpoint API from Productsup, for root endpoint.
  name: Productsup Root endpoint API
  slug: productsup-root-endpoint-api
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: Stream management endpoints
  name: Productsup Streams API
  slug: productsup-streams-api
- baseURL: https://stream-api.productsup.com
  baseurl_source: declared
  description: '[BETA] Webhook management and payload endpoints'
  name: Productsup Webhooks API
  slug: productsup-webhooks-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/productsup/agentic-access/productsup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/productsup-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/productsup/rate-limits/productsup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/productsup-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/productsup/rules/productsup-rules.yml
  title: ''
  type: Spectral
  url: rules/productsup-rules.yml
- group: design
  href: https://artifacts.apis.io/productsup/json-ld/productsup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/productsup-context.jsonld
- group: design
  href: https://artifacts.apis.io/productsup/vocabulary/productsup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/productsup-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/productsup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/productsup/data-model/productsup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/productsup-data-model.yml
- group: operate
  href: https://artifacts.apis.io/productsup/changelog/productsup-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/productsup-changelog.yml
- group: design
  href: https://artifacts.apis.io/productsup/conventions/productsup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/productsup-conventions.yml
- group: auth
  href: https://artifacts.apis.io/productsup/authentication/productsup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/productsup-authentication.yml
- group: design
  href: https://artifacts.apis.io/productsup/errors/productsup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/productsup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/productsup/conformance/productsup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/productsup-conformance.yml
- group: agent
  href: https://artifacts.apis.io/productsup/llms/productsup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/productsup-llms.txt
- group: other
  href: https://artifacts.apis.io/productsup/hosts/productsup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/productsup-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.productsup.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.productsup.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.productsup.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.productsup.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.productsup.com/about/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.productsup.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.productsup.com/docs/stream-api/import-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.productsup.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.productsup.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/productsup/security/productsup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productsup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.productsup.com
created: '2026-12-19'
description: Productsup provides a comprehensive platform for feed management, content syndication, and product data optimization across e‑commerce marketplaces, retailers, and advertising channels. Their solutions include AI‑powered product content, smart mapping, feed experimentation, and managed services, enabling brands to scale listings, improve discoverability, and drive performance in the digital commerce ecosystem.
image: https://images.ctfassets.net/q17uls4wkkdz/1VABowSW9DbULqHFWRWmvK/ac8c9658aa95b8077aa303201403ae84/Productsup_platform_-_Open_graph.gif
json_schemas:
- name: StreamObjectRef
  property_count: 3
  slug: productsup-stream-object-ref
- name: WebhookObjectRef
  property_count: 2
  slug: productsup-webhook-object-ref
jsonld:
- class_count: 18
  name: Productsup Context
  property_count: 29
  slug: productsup-context
layout: provider
modified: '2026-12-19'
name: Productsup
nav: Providers
network: true
overview: 'Productsup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Batches API, Consumer Offsets API, Items API, and 4 more. Tagged areas include Feed Management, Content Syndication, Commerce Platform, Product Data, and Advertising.


  The Productsup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Productsup''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 6
  name: Productsup Rate Limits
  slug: productsup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Productsup API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 5
  slug: productsup-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.32
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 43.6
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Productsup Authentication
  slug: productsup-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Productsup Domain Security
  slug: productsup-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: productsup-stream-lifecycle
  slug: productsup-stream-lifecycle
  url: https://artifacts.apis.io/productsup/skills/productsup-stream-lifecycle.md
- name: productsup-upload-products
  slug: productsup-upload-products
  url: https://artifacts.apis.io/productsup/skills/productsup-upload-products.md
- name: productsup-webhook-create-and-send
  slug: productsup-webhook-create-and-send
  url: https://artifacts.apis.io/productsup/skills/productsup-webhook-create-and-send.md
slug: productsup
tags:
- Feed Management
- Content Syndication
- Commerce Platform
- Product Data
- Advertising
- Marketplace
- AI Channels
- Supplier Onboarding
website: https://www.productsup.com
---
