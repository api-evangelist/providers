---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
- description: Provides endpoints to list brands, models, years, variants and retrieve 360° vehicle images via VIN or licence plate.
  name: Vehicle Imagery API
  slug: vehicle-imagery-api
- baseURL: https://api.vehicleimagery.com
  baseurl_source: declared
  description: Vehicle Imagery API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Vehicle Imagery API
  slug: vehicleimagery-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/vehicleimagery-com/plans/vehicleimagery-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vehicleimagery-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vehicleimagery-com/rules/vehicleimagery-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vehicleimagery-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vehicleimagery-com/json-ld/vehicleimagery-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vehicleimagery-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vehicleimagery-com/vocabulary/vehicleimagery-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vehicleimagery-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vehicleimagery-com/data-model/vehicleimagery-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vehicleimagery-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vehicleimagery-com/changelog/vehicleimagery-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vehicleimagery-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vehicleimagery-com/authentication/vehicleimagery-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vehicleimagery-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vehicleimagery-com/conformance/vehicleimagery-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vehicleimagery-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vehicleimagery-com/llms/vehicleimagery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vehicleimagery-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vehicleimagery-com/hosts/vehicleimagery-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vehicleimagery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vehicleimagery-com/vendors/vehicleimagery-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vehicleimagery-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vehicleimagery.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://vehicleimagery.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vehicleimagery.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://vehicleimagery.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vehicleimagery
- group: start
  title: ''
  type: GettingStarted
  url: https://vehicleimagery.com/documentation/get-started
- group: company
  title: ''
  type: Blog
  url: https://vehicleimagery.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.vehicleimagery.com
- group: docs
  title: ''
  type: APIReference
  url: https://vehicleimagery.com/changelog
- group: auth
  href: https://artifacts.apis.io/vehicleimagery-com/security/vehicleimagery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vehicleimagery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vehicleimagery.com
- group: docs
  title: ''
  type: Documentation
  url: https://vehicleimagery.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://vehicleimagery.com/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://vehicleimagery.com/faq
coverage:
  checked: '2026-12-21'
  detail: Documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec is publicly accessible.
  evidence:
  - status: 200
    url: https://vehicleimagery.com/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Vehicle Imagery provides a studio‑quality automotive imagery API that delivers high‑resolution car images for any make, model, colour and year. The service offers multiple viewing angles, supports both current and historic model years, and is delivered via a global CDN for fast access. It is designed for developers building automotive visualizations, configurators, marketing tools, and any application needing realistic vehicle renderings.
image: https://vehicleimagery.com/assets/og-default.jpg
json_schemas:
- name: GetApiMercedesBenzCClassCclaidSedanAmgLineFrontLeftResponse
  property_count: 6
  slug: vehicleimagery-com-get-api-mercedes-benz-cclass-cclaid-sedan-amg-line-front-left-response
jsonld:
- class_count: 1
  name: Vehicleimagery Com Context
  property_count: 3
  slug: vehicleimagery-com-context
layout: provider
modified: '2026-12-21'
name: Vehicle Imagery
nav: Providers
network: true
overview: 'Vehicle Imagery is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive Imagery, Vehicle Image API, VIN Lookup, Leasing, and Rentals.


  The Vehicle Imagery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vehicle Imagery''s developer surface includes changelog, authentication, getting-started guide, engineering blog, API reference, documentation, pricing, and 18 more developer resources.'
plans:
- name: Vehicle Imagery Plans Pricing
  plan_count: 3
  slug: vehicleimagery-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Vehicle Imagery API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: vehicleimagery-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 41.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vehicle Imagery Authentication
  slug: vehicleimagery-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vehicle Imagery Domain Security
  slug: vehicleimagery-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vehicleimagery-com
tags:
- Automotive Imagery
- Vehicle Image API
- VIN Lookup
- Leasing
- Rentals
- Marketplace
- Insurance
website: https://vehicleimagery.com
---
