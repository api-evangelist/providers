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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tru-Stock AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Tru-Stock AI API
  slug: tru-stock-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/tru-stock-ai/capabilities/tru-stock-ai-capability-edges.yml
  title: Tru-Stock AI Business Capability Map
  type: CapabilityMap
  url: capabilities/tru-stock-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tru-stock-ai/plans/tru-stock-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tru-stock-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tru-stock-ai/rules/tru-stock-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tru-stock-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tru-stock-ai/json-ld/tru-stock-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tru-stock-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tru-stock-ai/vocabulary/tru-stock-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tru-stock-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tru-stock-ai/data-model/tru-stock-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tru-stock-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tru-stock-ai/changelog/tru-stock-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tru-stock-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/tru-stock-ai/conformance/tru-stock-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tru-stock-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/tru-stock-ai/hosts/tru-stock-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tru-stock-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tru-stock-ai/vendors/tru-stock-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tru-stock-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tru-stock.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tru-stock.ai/help
- group: start
  title: ''
  type: SignUp
  url: https://www.tru-stock.ai/signup
- group: auth
  title: ''
  type: Security
  url: https://www.tru-stock.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tru-stock.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tru-stock.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tru-stock.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tru-stock.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.tru-stock.ai/blog
- group: auth
  href: https://artifacts.apis.io/tru-stock-ai/security/tru-stock-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tru-stock-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tru-stock-ai/security/tru-stock-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tru-stock-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tru-stock.ai/
coverage:
  checked: '2026-11-27'
  detail: Provider documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.tru-stock.ai/api-docs/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Tru-Stock AI provides AI‑enhanced inventory control software for small and mid‑sized distributors. It offers statistical reorder recommendations, dead‑stock recovery, and demand radar insights, delivering plain‑English AI notes on each part. The platform supports data sync via automatic flows or CSV/Excel uploads and includes a read‑only REST API for professional, growth, and enterprise tiers. Based in Louisville, KY, Tru‑Stock AI aims to optimize inventory turnover and reduce idle capital for distributors.
image: https://www.tru-stock.ai/opengraph-image.png?cfb70f942a629bf8
json_schemas:
- name: GetApiItemsIdResponse
  property_count: 9
  slug: tru-stock-ai-get-api-items-id-response
- name: GetApiItemsResponse
  property_count: 4
  slug: tru-stock-ai-get-api-items-response
- name: GetApiPartsCompanionsResponse
  property_count: 10
  slug: tru-stock-ai-get-api-parts-companions-response
- name: GetApiV1HealthResponse
  property_count: 9
  slug: tru-stock-ai-get-api-v1-health-response
- name: PostApiPartsUploadResponse
  property_count: 4
  slug: tru-stock-ai-post-api-parts-upload-response
- name: PutApiItemsRequest
  property_count: 6
  slug: tru-stock-ai-put-api-items-request
jsonld:
- class_count: 25
  name: Tru Stock Ai Context
  property_count: 50
  slug: tru-stock-ai-context
layout: provider
modified: '2026-11-27'
name: Tru-Stock AI
nav: Providers
network: true
overview: 'Tru-Stock AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inventory, Artificial Intelligence, Distribution, and Software.


  The Tru-Stock AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tru-Stock AI''s developer surface includes changelog, support, signup flow, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Tru-Stock AI Plans Pricing
  plan_count: 4
  slug: tru-stock-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Tru-Stock AI API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: tru-stock-ai-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.33
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 35.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tru-Stock AI Domain Security
  slug: tru-stock-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tru-Stock AI Vulnerability Disclosure
  slug: tru-stock-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: tru-stock-ai
tags:
- Company
- Inventory
- Artificial Intelligence
- Distribution
- Software
website: https://tru-stock.ai/
---
