---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Estated Agentic Access
  operation_count: 1
  slug: estated-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://apis.estated.com
  baseurl_source: declared
  description: The Property API from Estated — 1 operation(s) for property.
  name: Estated Property API
  slug: estated-property-api
artifact_total: 15
collections:
- collection_type: open
  name: Estated Data Property API
  slug: open-estated-property-api
- collection_type: open
  name: Estated Property Data API
  slug: open-estated-property-data-api
common:
- group: agent
  href: https://artifacts.apis.io/estated/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/estated/rules/estated-rules.yml
  title: ''
  type: Spectral
  url: rules/estated-rules.yml
- group: design
  href: https://artifacts.apis.io/estated/rules/estated-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/estated-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/estated/data-model/estated-data-model.yml
  title: ''
  type: DataModel
  url: data-model/estated-data-model.yml
- group: design
  href: https://artifacts.apis.io/estated/errors/estated-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/estated-problem-types.yml
- group: design
  href: https://artifacts.apis.io/estated/conformance/estated-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estated-conformance.yml
- group: other
  href: https://artifacts.apis.io/estated/hosts/estated-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estated-hosts.yml
- group: build
  href: https://artifacts.apis.io/estated/packages/estated-packages.yml
  title: ''
  type: SDKs
  url: packages/estated-packages.yml
- group: build
  href: https://artifacts.apis.io/estated/packages/estated-packages.yml
  title: ''
  type: Packages
  url: packages/estated-packages.yml
- group: other
  href: https://artifacts.apis.io/estated/capabilities/estated-capability-edges.yml
  title: Estated Business Capability Map
  type: CapabilityMap
  url: capabilities/estated-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/estated/plans/estated-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estated-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/estated/rate-limits/estated-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/estated-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/estated/finops/estated-finops.yml
  title: ''
  type: FinOps
  url: finops/estated-finops.yml
- group: agent
  href: https://artifacts.apis.io/estated/agentic-access/estated-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/estated-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/estated/security/estated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estated-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/estated/authentication/estated-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estated-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://estated.com
- group: other
  title: ''
  type: Developers
  url: https://estated.com/developers/docs/v4
- group: docs
  title: ''
  type: Documentation
  url: https://estated.com/developers/docs/v4/property/overview
- group: docs
  title: ''
  type: Schema
  url: https://estated.com/developers/docs/v4/property/schema
- group: start
  title: ''
  type: Signup
  url: https://estated.com/login
- group: other
  title: ''
  type: ParentCompany
  url: https://www.attomdata.com/
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://www.attomdata.com/news/company-news/attom-company-announcement-10/
- group: other
  title: ''
  type: ParentCompanyProduct
  url: https://www.attomdata.com/solutions/property-data-api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.attomdata.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.attomdata.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://www.attomdata.com/contact-us/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/estated
- group: other
  href: https://artifacts.apis.io/estated/privacy/estated-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/estated-privacy-policy.yml
coverage:
  checked: '2026-12-08'
  detail: Estated provides only HTML developer docs without a downloadable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://estated.com/developers/docs/v4
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Estated is a property-data company that operates a JSON REST API returning detailed U.S. residential and commercial property records — assessor data, parcel geometry, structure characteristics, taxes, assessments, market assessments, valuation (AVM), owner of record, deeds, and parcel boundaries. Lookups can be performed by split address, parsed address components, a single combined address string, or by FIPS county code + assessor parcel number (APN). The current public surface is the Property Data API v4 at `https://apis.estated.com/v4/property`, authenticated with a `token` query parameter. Estated was acquired by ATTOM Data in 2020 and its infrastructure is being migrated to ATTOM; the Estated developer documentation is scheduled to be deprecated during 2026, after which property data access will be served through ATTOM's documentation and endpoints. Existing Estated tokens continue to work through the transition and no integration changes are required during the migration
  window.
examples:
- key_count: 2
  name: Estated Get Property Example
  slug: estated-get-property-example
finops:
- has_sources: false
  method: generated
  name: Estated Finops
  primary_unit: ''
  service_category: ''
  slug: estated-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/estated.png
json_schemas:
- name: Estated Property
  property_count: 11
  slug: estated-property
jsonld:
- class_count: 48
  name: Estated Context
  property_count: 0
  slug: estated-context
layout: provider
modified: '2026-05-25'
name: Estated
nav: Providers
network: true
overview: 'Estated publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Property API. Tagged areas include Property Data, Real Estate, Property Records, Assessor, and APN.


  The Estated catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Estated''s developer surface includes authentication, documentation, signup flow, GitHub presence, and 25 more developer resources.'
plans:
- name: Estated Plans Pricing
  plan_count: 3
  slug: estated-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Estated Rate Limits
  slug: estated-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Estated — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: estated-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Estated API Rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: estated-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.37
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 70.2
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/estated/estated-2026-06-20T180825.png
security:
- kind: authentication
  name: Estated Authentication
  slug: estated-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Estated Domain Security
  slug: estated-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: get-property
  slug: estated-getproperty
  url: https://artifacts.apis.io/estated/skills/estated-getproperty.md
slug: estated
tags:
- Property Data
- Real Estate
- Property Records
- Assessor
- APN
- FIPS
- Deeds
- AVM
- Valuation
- Boundaries
- GIS
- Owner Of Record
- Tax Assessment
- Land Parcels
- Acquired
website: https://estated.com
---
