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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://symmetrical.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.symmetrical.ai/
- group: company
  title: ''
  type: Blog
  url: https://symmetrical.ai/pl/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://symmetrical.ai/pl/cennik
- group: start
  title: ''
  type: SignUp
  url: https://symmetrical.ai/pl/logowanie
- group: commercial
  title: ''
  type: TermsOfService
  url: https://symmetrical.ai/pl/regulamin-uslug-symmetrical
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://symmetrical.ai/polityka-prywatnosci
- group: auth
  href: https://artifacts.apis.io/symmetrical/security/symmetrical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symmetrical-domain-security.yml
- group: design
  href: https://artifacts.apis.io/symmetrical/conformance/symmetrical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/symmetrical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/symmetrical/conformance/symmetrical-conformance.yml
  title: ''
  type: Compliance
  url: conformance/symmetrical-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/symmetrical/terms/symmetrical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/symmetrical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/symmetrical/privacy/symmetrical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/symmetrical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/symmetrical/eligibility/symmetrical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/symmetrical-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/symmetrical/data-license/symmetrical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/symmetrical-data-license.yml
created: '2026-07-17'
description: Symmetrical.ai is a Polish-British HR and payroll fintech, founded in 2019 in Warsaw with offices in London and Barcelona and backed by Partech. It provides payroll and HR bureau outsourcing plus an HR platform automating wage calculation, digital document management, onboarding, leave and time tracking, and real-time analytics, alongside employee financial wellbeing tools such as earned-wage / salary-on-demand access. Symmetrical is ISO/IEC 27001 certified. The company operates an authentication-gated developer documentation portal (developer.symmetrical.ai) but publishes no public OpenAPI, API reference, or SDKs; this profile captures its public identity plus probed security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/symmetrical.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.symmetrical.ai over HTTP.
  name: Symmetrical MCP Server
  slug: symmetrical
modified: '2026-07-21'
name: Symmetrical
nav: Providers
network: true
overview: 'Symmetrical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Payroll, Human Resources, and Fintech.


  Symmetrical''s developer surface includes engineering blog, pricing, signup flow, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 18.8
      score: 20.0
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/symmetrical/symmetrical-2026-09-02T161447.png
security:
- kind: domain-security
  name: Symmetrical Domain Security
  slug: symmetrical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: symmetrical
tags:
- Company
- Financial Services
- Payroll
- Human Resources
- Fintech
- Earned Wage Access
- Poland
website: https://symmetrical.ai/
---
