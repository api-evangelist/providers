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
- group: company
  title: ''
  type: Website
  url: https://hdvi.com
- group: company
  title: ''
  type: About
  url: https://hdvi.com/about/
- group: company
  title: ''
  type: Blog
  url: https://hdvi.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://hdvi.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://hdvi.com/quote/
- group: start
  title: ''
  type: Login
  url: https://hdvi.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hdvi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hdvi.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://hdvi.com/newsroom/hdvi-soc2/
- group: agent
  href: https://artifacts.apis.io/hdvi/llms/hdvi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hdvi-llms.txt
- group: auth
  href: https://artifacts.apis.io/hdvi/security/hdvi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hdvi-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hdvi/conformance/hdvi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hdvi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hdvi/well-known/hdvi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hdvi-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/hdvi/terms/hdvi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hdvi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hdvi/privacy/hdvi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hdvi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hdvi/compliance/hdvi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hdvi-compliance.yml
- group: other
  href: https://artifacts.apis.io/hdvi/eligibility/hdvi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hdvi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hdvi/data-license/hdvi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hdvi-data-license.yml
created: '2026-07-17'
description: HDVI (High Definition Vehicle Insurance) is a Chicago-based commercial trucking insurance company delivering modern, data-driven coverage for small and mid-size fleet operators. Its flagship HDVI Shift product uses integrated telematics and safety data to dynamically price premiums, rewarding safe driving with monthly discounts of up to 20 percent, and its Fleet Portal gives fleets tools to improve safety, reduce risk, maintain compliance, and lower costs. HDVI was added to the API Evangelist network as a portfolio company of 8vc. As of this enrichment pass the company publishes no public developer portal, API documentation, SDKs, or OpenAPI; it operates a customer-facing Fleet Portal and telematics/ELD/dash-cam partner integrations rather than an open developer program. This profile captures the company's real public identity, its published llms.txt, its SOC 2 Type 2 compliance posture, and domain-security posture.
image: https://hdvi.com/wp-content/uploads/2023/01/HDVI-logo-social-tile.png
layout: provider
modified: '2026-07-19'
name: HDVI (High Definition Vehicle Insurance)
nav: Providers
network: true
overview: 'HDVI (High Definition Vehicle Insurance) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Commercial Trucking, and Fleet Management.


  HDVI (High Definition Vehicle Insurance)''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 16.6
      score: 17.0
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hdvi/hdvi-2026-07-25T220815.png
security:
- kind: domain-security
  name: HDVI (High Definition Vehicle Insurance) Domain Security
  slug: hdvi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hdvi
tags:
- Company
- Insurance
- Insurtech
- Commercial Trucking
- Fleet Management
- Telematics
- Vehicle Insurance
- Risk Management
website: https://hdvi.com
---
