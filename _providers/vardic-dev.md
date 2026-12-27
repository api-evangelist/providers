---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Vardic Agentic Access
  operation_count: 30
  slug: vardic-dev-agentic-access
  summary_line: 30 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: Plan and usage
  name: Vardic Account API
  slug: vardic-dev-account-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: Companies House profile, filings and risk flags
  name: Vardic Companies API
  slug: vardic-dev-companies-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: UK forecourt fuel prices
  name: Vardic Fuel API
  slug: vardic-dev-fuel-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: Area codes, flood risk, crime and schools for a postcode
  name: Vardic Postcodes API
  slug: vardic-dev-postcodes-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: Screening against the UK, OFAC and EU sanctions lists
  name: Vardic Sanctions API
  slug: vardic-dev-sanctions-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: HMRC VAT number validation and EORI checks
  name: Vardic VAT API
  slug: vardic-dev-vat-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: DVLA vehicle record and DVSA MOT history
  name: Vardic Vehicles API
  slug: vardic-dev-vehicles-api
- baseURL: https://api.vardic.dev
  baseurl_source: declared
  description: Webhooks before MOT or tax expiry, or when a company changes
  name: Vardic Watches API
  slug: vardic-dev-watches-api
artifact_total: 25
asyncapis:
- description: ''
  name: Vardic Dev Webhooks
  slug: vardic-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/vardic-dev/agentic-access/vardic-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vardic-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vardic-dev/plans/vardic-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vardic-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vardic-dev/rules/vardic-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/vardic-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/vardic-dev/json-ld/vardic-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vardic-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/vardic-dev/vocabulary/vardic-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vardic-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vardic-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vardic-dev/asyncapi/vardic-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vardic-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vardic-dev/data-model/vardic-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vardic-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vardic-dev/changelog/vardic-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vardic-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vardic-dev/authentication/vardic-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vardic-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/vardic-dev/errors/vardic-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vardic-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vardic-dev/conformance/vardic-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vardic-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vardic-dev/llms/vardic-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vardic-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/vardic-dev/well-known/vardic-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vardic-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/vardic-dev/well-known/vardic-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vardic-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/vardic-dev/well-known/vardic-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vardic-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/vardic-dev/hosts/vardic-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vardic-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/vardic-dev/vendors/vardic-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vardic-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://vardic.dev/status
- group: start
  title: ''
  type: SignUp
  url: https://vardic.dev/signup
- group: auth
  title: ''
  type: Security
  url: https://vardic.dev/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://vardic.dev/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.vardic.dev</code
- group: docs
  title: ''
  type: APIReference
  url: https://vardic.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/vardic-dev/security/vardic-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vardic-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vardic-dev/security/vardic-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vardic-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vardic.dev
- group: docs
  title: ''
  type: Documentation
  url: https://vardic.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://vardic.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vardic.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vardic.dev/privacy
created: '2026-12-06'
description: Vardic provides a unified API offering UK vehicle data (DVLA and MOT history), company information from Companies House, sanctions screening for UK, US and EU, postcode lookup and fuel price data, all accessible with a single API key. The service includes a free tier and sandbox access for testing, with detailed documentation and an OpenAPI specification available.
image: https://vardic.dev/brand/og.png
json_schemas:
- name: Check
  property_count: 6
  slug: vardic-dev-check
- name: Meta
  property_count: 8
  slug: vardic-dev-meta
- name: PostcodeCheck
  property_count: 5
  slug: vardic-dev-postcode-check
- name: ScreenQuery
  property_count: 9
  slug: vardic-dev-screen-query
- name: ScreenResult
  property_count: 6
  slug: vardic-dev-screen-result
- name: Vehicle
  property_count: 24
  slug: vardic-dev-vehicle
jsonld:
- class_count: 10
  name: Vardic Dev Context
  property_count: 85
  slug: vardic-dev-context
layout: provider
modified: '2026-12-06'
name: Vardic
nav: Providers
network: true
overview: 'Vardic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Companies API, Fuel API, and 5 more. Tagged areas include Company, United Kingdom, Vehicle Data, Company Info, and Sanctions.


  The Vardic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vardic''s developer surface includes changelog, authentication, signup flow, API reference, documentation, pricing, and 25 more developer resources.'
plans:
- name: Vardic Plans Pricing
  plan_count: 5
  slug: vardic-dev-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Vardic API Rules
  rule_count: 70
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 5
  slug: vardic-dev-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.29
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vardic Authentication
  slug: vardic-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vardic Domain Security
  slug: vardic-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vardic Vulnerability Disclosure
  slug: vardic-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: vardic-dev-lookup-vehicles
  slug: vardic-dev-lookup-vehicles
  url: https://artifacts.apis.io/vardic-dev/skills/vardic-dev-lookup-vehicles.md
- name: vardic-dev-screen-sanctions
  slug: vardic-dev-screen-sanctions
  url: https://artifacts.apis.io/vardic-dev/skills/vardic-dev-screen-sanctions.md
- name: vardic-dev-watches-create-and-test
  slug: vardic-dev-watches-create-and-test
  url: https://artifacts.apis.io/vardic-dev/skills/vardic-dev-watches-create-and-test.md
slug: vardic-dev
tags:
- Company
- United Kingdom
- Vehicle Data
- Company Info
- Sanctions
website: https://vardic.dev
---
