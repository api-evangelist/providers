---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for MarketHQ providing market intelligence endpoints.
  name: MarketHQ API
  slug: markethq-api
- description: 'MarketHQ API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MarketHQ API
  slug: markethq-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/markethq-ai/capabilities/markethq-ai-capability-edges.yml
  title: MarketHQ Business Capability Map
  type: CapabilityMap
  url: capabilities/markethq-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/markethq-ai/plans/markethq-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markethq-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/markethq-ai/rules/markethq-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/markethq-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/markethq-ai/json-ld/markethq-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/markethq-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/markethq-ai/vocabulary/markethq-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/markethq-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/markethq-ai/data-model/markethq-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/markethq-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/markethq-ai/conformance/markethq-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markethq-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/markethq-ai/llms/markethq-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markethq-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/markethq-ai/hosts/markethq-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markethq-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/markethq-ai/vendors/markethq-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/markethq-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://markethq.ai/security
- group: start
  title: ''
  type: Login
  url: https://markethq.ai/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://markethq.ai/blog/getting-started-with-developer-community-monitoring
- group: auth
  href: https://artifacts.apis.io/markethq-ai/security/markethq-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markethq-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markethq.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://markethq.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://markethq.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://markethq.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markethq.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markethq.ai/privacy
coverage:
  checked: '2026-11-18'
  detail: Documentation exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is publicly available.
  evidence:
  - status: 200
    url: https://markethq.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MarketHQ provides AI‑enhanced visibility tools that help brands get named in AI‑generated answers. Their platform monitors sources like Reddit, X, LinkedIn, YouTube, and major search engines, then uses a team of five AI agents to draft outreach, SEO briefs, and replies to improve brand presence in AI outputs. Pricing starts at $29/mo for a Lite plan and scales up to enterprise solutions.
image: https://markethq.ai/opengraph-image?d69bfec46d438f9f
json_schemas:
- name: PostApiV1MentionsRequest
  property_count: 3
  slug: markethq-ai-post-api-v1-mentions-request
- name: PostApiV1OutcomesRequest
  property_count: 3
  slug: markethq-ai-post-api-v1-outcomes-request
- name: PostApiV1TasksIdRequest
  property_count: 1
  slug: markethq-ai-post-api-v1-tasks-id-request
- name: PostContentOutlineRequest
  property_count: 1
  slug: markethq-ai-post-content-outline-request
- name: PostOutcomesRequest
  property_count: 3
  slug: markethq-ai-post-outcomes-request
- name: PostTasksIdClaimRequest
  property_count: 1
  slug: markethq-ai-post-tasks-id-claim-request
jsonld:
- class_count: 7
  name: Markethq Ai Context
  property_count: 5
  slug: markethq-ai-context
layout: provider
modified: '2026-11-17'
name: MarketHQ
nav: Providers
network: true
overview: 'MarketHQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Visibility, Software-as-a-Service, and Company.


  The MarketHQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketHQ''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: MarketHQ Plans Pricing
  plan_count: 4
  slug: markethq-ai-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: MarketHQ API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: markethq-ai-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.21
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markethq-ai/markethq-ai-2026-12-08T230154.png
security:
- kind: domain-security
  name: MarketHQ Domain Security
  slug: markethq-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markethq-ai
tags:
- Artificial Intelligence
- Marketing
- Visibility
- Software-as-a-Service
- Company
website: https://markethq.ai/
---
