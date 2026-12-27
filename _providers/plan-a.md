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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/plan-a/security/plan-a-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plan-a-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plana.earth
- group: operate
  title: ''
  type: StatusPage
  url: https://plana.statuspage.io/
- group: company
  title: ''
  type: Blog
  url: https://plana.earth/academy
- group: start
  title: ''
  type: SignUp
  url: https://plana.earth/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.plana.earth/v3/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plana.earth/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plana.earth/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://plana.earth/security
- group: commercial
  href: https://artifacts.apis.io/plan-a/terms/plan-a-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plan-a-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plan-a/privacy/plan-a-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plan-a-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plan-a/compliance/plan-a-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plan-a-compliance.yml
- group: other
  href: https://artifacts.apis.io/plan-a/eligibility/plan-a-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plan-a-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/plan-a/data-license/plan-a-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plan-a-data-license.yml
created: '2026-07-17'
description: Plan A is a Berlin-based sustainability technology company providing certified carbon accounting and ESG management software that helps businesses measure, report, and reduce their greenhouse gas emissions. The platform is built on GHG Protocol standards, is SOC 2 Type II certified, and offers AI-enhanced emissions intelligence, supplier engagement, decarbonisation planning, and regulatory reporting (CSRD/ESRS). Plan A operates enterprise data integrations via custom APIs but does not publish a public developer platform, OpenAPI specification, or API reference. Backed by HV Capital and Lightspeed Venture Partners; surfaced to the API Evangelist network as a VC-portfolio lead and enriched with verified public identity and web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plan-a.png
layout: provider
modified: '2026-07-20'
name: Plan A
nav: Providers
network: true
overview: 'Plan A is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Energy, Carbon Accounting, Sustainability, and ESG.


  Plan A''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 17.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plan-a/plan-a-2026-09-02T151358.png
security:
- kind: domain-security
  name: Plan A Domain Security
  slug: plan-a-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plan-a
tags:
- Company
- Climate Energy
- Carbon Accounting
- Sustainability
- ESG
- Emissions
- GHG Protocol
- Climate Tech
website: https://plana.earth
---
