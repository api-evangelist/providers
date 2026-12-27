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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Greenpixie Agentic Access
  operation_count: 4
  slug: greenpixie-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- baseURL: https://api.greenpixie.com
  baseurl_source: declared
  description: 'Sustainability factors for AWS, GCP, and Azure services. Join these onto your own cloud billing or usage data to enrich it with sustainability metrics, including: - **Electricity usage** (kWh) - **CO2'
  name: Greenpixie Rate cards API
  slug: greenpixie-rate-cards-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/greenpixie/capabilities/greenpixie-capability-edges.yml
  title: Greenpixie Business Capability Map
  type: CapabilityMap
  url: capabilities/greenpixie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/greenpixie/agentic-access/greenpixie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/greenpixie-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/rules/greenpixie-rules.yml
  title: ''
  type: Spectral
  url: rules/greenpixie-rules.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/json-ld/greenpixie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/greenpixie-context.jsonld
- group: design
  href: https://artifacts.apis.io/greenpixie/vocabulary/greenpixie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/greenpixie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/greenpixie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/data-model/greenpixie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/greenpixie-data-model.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/conventions/greenpixie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/greenpixie-conventions.yml
- group: auth
  href: https://artifacts.apis.io/greenpixie/authentication/greenpixie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/greenpixie-authentication.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/lifecycle/greenpixie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/greenpixie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/errors/greenpixie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/greenpixie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/greenpixie/conformance/greenpixie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greenpixie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/greenpixie/llms/greenpixie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greenpixie-llms.txt
- group: agent
  href: https://artifacts.apis.io/greenpixie/well-known/greenpixie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greenpixie-well-known.yml
- group: other
  href: https://artifacts.apis.io/greenpixie/hosts/greenpixie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenpixie-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenpixie/vendors/greenpixie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenpixie-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://greenpixie.com/docs/guides/getting-started-api
- group: auth
  href: https://artifacts.apis.io/greenpixie/security/greenpixie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenpixie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenpixie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://greenpixie.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://greenpixie.com/docs/reference
- group: company
  title: ''
  type: Blog
  url: https://greenpixie.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.greenpixie.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greenpixie.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://greenpixie.com/docs/llms.txt
created: '2026-11-24'
description: Greenpixie is a GreenOps / cloud sustainability data company that measures the electricity, carbon (operational and embodied) and water impact of cloud and AI usage. Its Ratecard API serves per-unit sustainability factors for AWS, Azure and Google Cloud, grid carbon-intensity ratecards for every cloud region, and an AI ratecard covering 220+ models, designed to be joined onto a customer's own billing data (AWS CUR, Azure usage detail, GCP billing export).
image: https://greenpixie.com/media/greenpixie-share.png
json_schemas:
- name: AIModelRatecardResponse
  property_count: 6
  slug: greenpixie-aimodel-ratecard-response
- name: EnrichedCloudResponse
  property_count: 10
  slug: greenpixie-enriched-cloud-response
- name: GridRatecardResponse
  property_count: 5
  slug: greenpixie-grid-ratecard-response
- name: RatecardDiscoveryResponse
  property_count: 3
  slug: greenpixie-ratecard-discovery-response
jsonld:
- class_count: 15
  name: Greenpixie Context
  property_count: 59
  slug: greenpixie-context
layout: provider
modified: '2026-11-24'
name: Greenpixie
nav: Providers
network: true
overview: 'Greenpixie publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Rate cards API. Tagged areas include Company, Sustainability, Green Ops, FinOps, and Carbon Emissions.


  The Greenpixie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Greenpixie''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 20 more developer resources.'
plans:
- name: Greenpixie Plans Pricing
  plan_count: 0
  slug: greenpixie-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Greenpixie Rate Limits
  slug: greenpixie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Greenpixie API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: greenpixie-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/greenpixie/greenpixie-2026-12-08T213245.png
security:
- kind: authentication
  name: Greenpixie Authentication
  slug: greenpixie-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Greenpixie Domain Security
  slug: greenpixie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: greenpixie-compare-ai-models
  slug: greenpixie-compare-ai-models
  url: https://artifacts.apis.io/greenpixie/skills/greenpixie-compare-ai-models.md
- name: greenpixie-enrich-cloud-billing
  slug: greenpixie-enrich-cloud-billing
  url: https://artifacts.apis.io/greenpixie/skills/greenpixie-enrich-cloud-billing.md
slug: greenpixie
tags:
- Company
- Sustainability
- Green Ops
- FinOps
- Carbon Emissions
- Cloud Computing
- Artificial Intelligence
website: https://greenpixie.com/
---
