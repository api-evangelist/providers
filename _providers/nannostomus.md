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
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nannostomus Agentic Access
  operation_count: 2
  slug: nannostomus-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://sexoffenders.api.intsurfing.com
  baseurl_source: declared
  description: Search U.S. public sex offender registry records by name and state (exact, case-insensitive, AND-combined filters) or by geographic coordinates within a radius (GEO search). Responses are JSON with pa
  name: Nannostomus Sex Offender API
  slug: nannostomus
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/nannostomus/agentic-access/nannostomus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nannostomus-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/rules/nannostomus-rules.yml
  title: ''
  type: Spectral
  url: rules/nannostomus-rules.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/json-ld/nannostomus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nannostomus-context.jsonld
- group: design
  href: https://artifacts.apis.io/nannostomus/vocabulary/nannostomus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nannostomus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nannostomus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/data-model/nannostomus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nannostomus-data-model.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/conventions/nannostomus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nannostomus-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nannostomus/security/nannostomus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nannostomus-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/nannostomus/lifecycle/nannostomus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nannostomus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/lifecycle/nannostomus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nannostomus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/errors/nannostomus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nannostomus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nannostomus/conformance/nannostomus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nannostomus-conformance.yml
- group: other
  href: https://artifacts.apis.io/nannostomus/hosts/nannostomus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nannostomus-hosts.yml
- group: other
  href: https://artifacts.apis.io/nannostomus/vendors/nannostomus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nannostomus-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.nannostomus.com/status/
- group: auth
  href: https://artifacts.apis.io/nannostomus/authentication/nannostomus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nannostomus-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/nannostomus/plans/nannostomus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nannostomus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nannostomus/rate-limits/nannostomus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nannostomus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nannostomus/finops/nannostomus-finops.yml
  title: ''
  type: FinOps
  url: finops/nannostomus-finops.yml
- group: auth
  href: https://artifacts.apis.io/nannostomus/security/nannostomus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nannostomus-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intsurfing
- group: company
  title: ''
  type: Website
  url: https://www.nannostomus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.nannostomus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nannostomus.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nannostomus.com/api/#pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nannostomus.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.api.intsurfing.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.api.intsurfing.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: mailto:support@intsurfing.com
- group: other
  title: ''
  type: Subprocessors
  url: https://www.nannostomus.com/trust-center/
created: '2024-11-13'
description: 'Nannostomus, operated by Intsurfing LLC, publishes the Nannostomus Sex Offender API, a hosted REST API over U.S. public sex offender registry data collected from all 50 states, DC, U.S. territories and available tribal registries. It offers offender search by name and state and a GEO search that returns registry records within a radius of a latitude/longitude. Data is fully reloaded monthly with cumulative historical retention, stable record IDs, per-state deduplication and geocoded addresses, and a monthly record report publishes dataset changes. Access is self-service with an x-api-key header through the Intsurfing API platform: 50 free requests without a payment card, 100 free requests per month with a card, then progressive pay-as-you-go pricing. Nannostomus also sells a monthly CSV dataset and web scraping services.'
finops:
- has_sources: false
  method: generated
  name: Nannostomus Finops
  primary_unit: request
  service_category: API
  slug: nannostomus-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nannostomus.png
json_schemas:
- name: OffendersSearchResponse
  property_count: 5
  slug: nannostomus-offenders-search-response
jsonld:
- class_count: 7
  name: Nannostomus Context
  property_count: 86
  slug: nannostomus-context
layout: provider
modified: '2026-12-22'
name: Nannostomus
nav: Providers
network: true
overview: 'Nannostomus publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Sex Offender API. Tagged areas include Public Safety, Sex Offenders, Government, Search, and Records.


  The Nannostomus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nannostomus'' developer surface includes authentication, documentation, pricing, engineering blog, support, and 25 more developer resources.'
plans:
- name: Nannostomus Plans Pricing
  plan_count: 7
  slug: nannostomus-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Nannostomus Rate Limits
  slug: nannostomus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Nannostomus API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: nannostomus-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 13.3
      score: 28.1
      weight: 0.15
    base: 59.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.42
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 49.1
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 81.8
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 12.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nannostomus/nannostomus-2026-06-20T185936.png
security:
- kind: authentication
  name: Nannostomus Authentication
  slug: nannostomus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nannostomus Domain Security
  slug: nannostomus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nannostomus Trust Center
  slug: nannostomus-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: search-offenders-by-name
  slug: nannostomus-search-offenders-by-name
  url: https://artifacts.apis.io/nannostomus/skills/nannostomus-search-offenders-by-name.md
- name: search-offenders-near-location
  slug: nannostomus-search-offenders-near-location
  url: https://artifacts.apis.io/nannostomus/skills/nannostomus-search-offenders-near-location.md
slug: nannostomus
tags:
- Public Safety
- Sex Offenders
- Government
- Search
- Records
- Public Records
- Geospatial
- Background Checks
website: https://www.nannostomus.com/
---
