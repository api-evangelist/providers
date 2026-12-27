---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    cli: half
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
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Visor Agentic Access
  operation_count: 15
  slug: visor-vin-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://api.visor.vin
  baseurl_source: declared
  description: Find dealers, read a dealer profile, and list one dealer's inventory.
  name: Visor Dealers API
  slug: visor-vin-dealers-api
- baseURL: https://api.visor.vin
  baseurl_source: declared
  description: Search and count US vehicle listings, and look up one listing or VIN.
  name: Visor Inventory API
  slug: visor-vin-inventory-api
- baseURL: https://api.visor.vin
  baseurl_source: declared
  description: Turn shopper search text into vehicles, dealers, places, and ready-to-run listing queries.
  name: Visor Search API
  slug: visor-vin-search-api
- baseURL: https://api.visor.vin
  baseurl_source: declared
  description: 'OpenSpec vehicle specs by spec_ref: makes, models, model years, trims, and configurations. Not billable.'
  name: Visor Specs API
  slug: visor-vin-specs-api
- baseURL: https://api.visor.vin
  baseurl_source: declared
  description: Read your API account's metered usage. Not billable.
  name: Visor Usage API
  slug: visor-vin-usage-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/visor-vin/capabilities/visor-vin-capability-edges.yml
  title: Visor Business Capability Map
  type: CapabilityMap
  url: capabilities/visor-vin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/visor-vin/agentic-access/visor-vin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visor-vin-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/visor-vin/rules/visor-vin-rules.yml
  title: ''
  type: Spectral
  url: rules/visor-vin-rules.yml
- group: design
  href: https://artifacts.apis.io/visor-vin/json-ld/visor-vin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/visor-vin-context.jsonld
- group: design
  href: https://artifacts.apis.io/visor-vin/vocabulary/visor-vin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/visor-vin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/visor-vin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/visor-vin/data-model/visor-vin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visor-vin-data-model.yml
- group: build
  href: https://artifacts.apis.io/visor-vin/cli/visor-vin-cli.yml
  title: ''
  type: CLI
  url: cli/visor-vin-cli.yml
- group: operate
  href: https://artifacts.apis.io/visor-vin/changelog/visor-vin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/visor-vin-changelog.yml
- group: design
  href: https://artifacts.apis.io/visor-vin/conventions/visor-vin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/visor-vin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/visor-vin/authentication/visor-vin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visor-vin-authentication.yml
- group: design
  href: https://artifacts.apis.io/visor-vin/errors/visor-vin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visor-vin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visor-vin/conformance/visor-vin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visor-vin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/visor-vin/llms/visor-vin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visor-vin-llms.txt
- group: agent
  href: https://artifacts.apis.io/visor-vin/well-known/visor-vin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visor-vin-well-known.yml
- group: other
  href: https://artifacts.apis.io/visor-vin/hosts/visor-vin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visor-vin-hosts.yml
- group: other
  href: https://artifacts.apis.io/visor-vin/vendors/visor-vin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visor-vin-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visor.vin/terms.html
- group: operate
  title: ''
  type: Roadmap
  url: https://visor.vin/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visor.vin/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://visor.vin/changelog/pricing-breakdown-mk1
- group: start
  title: ''
  type: Login
  url: https://visor.vin/signin
- group: docs
  title: ''
  type: Documentation
  url: https://api.visor.vin/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://visor.vin/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://api.visor.vin/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.visor.vin\
- group: docs
  title: ''
  type: APIReference
  url: https://api.visor.vin/docs/api-reference/inventory/search-listings
- group: auth
  href: https://artifacts.apis.io/visor-vin/security/visor-vin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visor-vin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visor.vin/
created: '2026-11-28'
description: Visor provides a comprehensive car search platform that aggregates listings from dealers nationwide, offering detailed filters by make, model, location, VIN, and price. Users can explore market trends, view vehicle histories, and receive real-time updates on new and used inventory. The service aims to simplify the car buying process with an intuitive UI, extensive data coverage, and personalized notifications for price drops and new listings.
image: https://visor.vin/splash/og.webp
json_schemas:
- name: SpecNodeResponse
  property_count: 2
  slug: visor-vin-spec-node-response
jsonld:
- class_count: 8
  name: Visor Vin Context
  property_count: 4
  slug: visor-vin-context
layout: provider
modified: '2026-11-28'
name: Visor
nav: Providers
network: true
overview: 'Visor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dealers API, Inventory API, Search API, and 2 more. Tagged areas include Automotive, Car Search, Marketplace, Data API, and Vehicle Listings.


  The Visor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Visor''s developer surface includes CLI, changelog, authentication, pricing, documentation, getting-started guide, API reference, and 22 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Visor API Rules
  rule_count: 76
  severity_counts:
    error: 74
    hint: 0
    info: 1
    warn: 1
  slug: visor-vin-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 49.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Visor Authentication
  slug: visor-vin-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Visor Domain Security
  slug: visor-vin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visor-vin
tags:
- Automotive
- Car Search
- Marketplace
- Data API
- Vehicle Listings
website: https://visor.vin/
---
