---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Highland Electric Fleets Agentic Access
  operation_count: 14
  slug: highland-electric-fleets-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.highlandfleets.com
  baseurl_source: declared
  description: API for managing chargers and authentication for Highland Fleets
  name: Highland Fleets API
  slug: highland-fleets-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/highland-electric-fleets/agentic-access/highland-electric-fleets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/highland-electric-fleets-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-fleets/rules/highland-electric-fleets-rules.yml
  title: ''
  type: Spectral
  url: rules/highland-electric-fleets-rules.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-fleets/json-ld/highland-electric-fleets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/highland-electric-fleets-context.jsonld
- group: design
  href: https://artifacts.apis.io/highland-electric-fleets/vocabulary/highland-electric-fleets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/highland-electric-fleets-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-fleets/data-model/highland-electric-fleets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/highland-electric-fleets-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/highland-electric-fleets/errors/highland-electric-fleets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/highland-electric-fleets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-fleets/conformance/highland-electric-fleets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/highland-electric-fleets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/highland-electric-fleets/llms/highland-electric-fleets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highland-electric-fleets-llms.txt
- group: other
  href: https://artifacts.apis.io/highland-electric-fleets/hosts/highland-electric-fleets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highland-electric-fleets-hosts.yml
- group: other
  href: https://artifacts.apis.io/highland-electric-fleets/vendors/highland-electric-fleets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highland-electric-fleets-vendors.yml
- group: auth
  href: https://artifacts.apis.io/highland-electric-fleets/authentication/highland-electric-fleets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highland-electric-fleets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/highland-electric-fleets/security/highland-electric-fleets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/highland-electric-fleets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/highland-electric-fleets/security/highland-electric-fleets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highland-electric-fleets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://highlandfleets.com
- group: company
  title: ''
  type: Blog
  url: https://highlandfleets.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://highlandfleets.com/privacy-policy-3/
- group: docs
  title: ''
  type: Documentation
  url: https://highlandfleets.com/how-it-works/
- group: operate
  title: ''
  type: Support
  url: https://highlandfleets.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://highlandfleets.com/terms-of-service/
created: '2026-12-03'
description: Highland Electric Fleets provides electric school bus fleet electrification services across North America. The company designs, procures, installs, and manages electric bus fleets and charging infrastructure for school districts and municipalities. With over 1,000 electric buses deployed and $525M in grants secured, Highland offers end‑to‑end solutions including vehicle‑to‑grid services, energy management, and ongoing support. Their mission is to accelerate the transition to clean transportation in education, reducing emissions and operating costs for communities.
json_schemas:
- name: Charger
  property_count: 11
  slug: highland-electric-fleets-charger
- name: ChargingTransaction
  property_count: 55
  slug: highland-electric-fleets-charging-transaction
- name: Depot
  property_count: 9
  slug: highland-electric-fleets-depot
- name: DepotUtilizations
  property_count: 5
  slug: highland-electric-fleets-depot-utilizations
- name: Vehicle
  property_count: 11
  slug: highland-electric-fleets-vehicle
- name: VehicleTrip
  property_count: 9
  slug: highland-electric-fleets-vehicle-trip
jsonld:
- class_count: 10
  name: Highland Electric Fleets Context
  property_count: 101
  slug: highland-electric-fleets-context
layout: provider
modified: '2026-12-03'
name: Highland Electric Fleets
nav: Providers
network: true
overview: 'Highland Electric Fleets is listed with 1 API on the [APIs.io](https://apis.io/) network: Highland Fleets API. Tagged areas include Company, Electric Vehicles, Fleet Management, Education, and Clean Energy.


  The Highland Electric Fleets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Highland Electric Fleets'' developer surface includes authentication, engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Highland Electric Fleets API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: highland-electric-fleets-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 18.4
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 56.8
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/highland-electric-fleets/highland-electric-fleets-2026-12-08T214622.png
security:
- kind: authentication
  name: Highland Electric Fleets Authentication
  slug: highland-electric-fleets-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Highland Electric Fleets Domain Security
  slug: highland-electric-fleets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Highland Electric Fleets Vulnerability Disclosure
  slug: highland-electric-fleets-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: highland-electric-fleets
tags:
- Company
- Electric Vehicles
- Fleet Management
- Education
- Clean Energy
website: https://highlandfleets.com
---
