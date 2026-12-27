---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HelloMechaniX Agentic Access
  operation_count: 2
  slug: hellomechanix-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.hellomechanix.com
  baseurl_source: declared
  description: Public service information.
  name: HelloMechaniX Catalog API
  slug: hellomechanix-catalog-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/hellomechanix/agentic-access/hellomechanix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hellomechanix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hellomechanix/rules/hellomechanix-rules.yml
  title: ''
  type: Spectral
  url: rules/hellomechanix-rules.yml
- group: design
  href: https://artifacts.apis.io/hellomechanix/json-ld/hellomechanix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hellomechanix-context.jsonld
- group: design
  href: https://artifacts.apis.io/hellomechanix/vocabulary/hellomechanix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hellomechanix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hellomechanix/data-model/hellomechanix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hellomechanix-data-model.yml
- group: design
  href: https://artifacts.apis.io/hellomechanix/errors/hellomechanix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hellomechanix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hellomechanix/conformance/hellomechanix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hellomechanix-conformance.yml
- group: other
  href: https://artifacts.apis.io/hellomechanix/hosts/hellomechanix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hellomechanix-hosts.yml
- group: other
  href: https://artifacts.apis.io/hellomechanix/vendors/hellomechanix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hellomechanix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellomechanix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellomechanix.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.hellomechanix.com/login
- group: auth
  href: https://artifacts.apis.io/hellomechanix/security/hellomechanix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellomechanix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellomechanix.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.hellomechanix.com/developers.html
created: '2026-12-07'
description: HelloMechaniX is a Bangladesh‑based vehicle service marketplace offering independent, door‑step used‑car inspections. Customers can request a technician to examine a car’s engine, brakes, tyres and body at the seller’s address in Mohammadpur, Dhaka. Standard inspections start at ৳2,390 and include a photo report; a premium option adds an engine scan for ৳3,490. The service aims to provide transparent, trustworthy pre‑purchase assessments, helping buyers make informed decisions and avoid costly surprises.
image: https://www.hellomechanix.com/images/services/inspection.webp
json_schemas:
- name: ServiceCatalog
  property_count: 1
  slug: hellomechanix-service-catalog
jsonld:
- class_count: 5
  name: Hellomechanix Context
  property_count: 23
  slug: hellomechanix-context
layout: provider
modified: '2026-12-07'
name: HelloMechaniX
nav: Providers
network: true
overview: 'HelloMechaniX publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Catalog API. Tagged areas include Used Car Inspection, Dhaka, and Independent Inspection.


  The HelloMechaniX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HelloMechaniX''s developer surface includes documentation and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: HelloMechaniX API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: hellomechanix-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 34.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 45.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bangladesh
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hellomechanix/hellomechanix-2026-12-08T214308.png
security:
- kind: domain-security
  name: HelloMechaniX Domain Security
  slug: hellomechanix-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hellomechanix
tags:
- Used Car Inspection
- Dhaka
- Independent Inspection
website: https://www.hellomechanix.com
---
