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
api_count: 1
apis:
- description: Uplight markets a Developer Platform that exposes customer, program, eligibility, enrollment, device, and energy-flexibility data to utilities and ecosystem partners through APIs. The reference is pub
  name: Uplight Developer Platform API
  slug: uplight-developer-platform-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/uplight/security/uplight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uplight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uplight.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.uplight.com/developer/reference
- group: company
  title: ''
  type: About
  url: https://uplight.com/about-us/
- group: other
  title: ''
  type: Platform
  url: https://uplight.com/platform/
- group: company
  title: ''
  type: Partners
  url: https://uplight.com/partners/
- group: company
  title: ''
  type: Blog
  url: https://uplight.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://uplight.com/blog/feed/
- group: company
  title: ''
  type: Press
  url: https://uplight.com/press/
- group: commercial
  title: ''
  type: Privacy
  url: https://uplight.com/privacy-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uplight.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uplight.com/terms-of-service/
- group: other
  title: ''
  type: CookiePolicy
  url: https://uplight.com/cookie-policy/
- group: operate
  title: ''
  type: Contact
  url: https://uplight.com/contact-us/
- group: other
  title: ''
  type: Resources
  url: https://uplight.com/resources/
- group: auth
  title: ''
  type: Compliance
  url: https://uplight.com/resources/integrated-approach-security-privacy-compliance/
- group: design
  href: https://artifacts.apis.io/uplight/conformance/uplight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uplight-conformance.yml
- group: design
  href: https://artifacts.apis.io/uplight/lifecycle/uplight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uplight-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/uplight/llms/uplight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uplight-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Uplight-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uplight
- group: commercial
  href: https://artifacts.apis.io/uplight/terms/uplight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uplight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uplight/privacy/uplight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uplight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uplight/compliance/uplight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/uplight-compliance.yml
- group: other
  href: https://artifacts.apis.io/uplight/eligibility/uplight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uplight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uplight/ai-preferences/uplight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uplight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uplight/data-license/uplight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uplight-data-license.yml
created: '2026-07-27'
description: Uplight is a Boulder, Colorado energy technology company formed in 2019 from the merger of Tendril and Simple Energy and expanded through the acquisitions of EnergySavvy, FirstFuel, Ecotagious, EEme, and DERMS/VPP provider AutoGrid (closed February 2024). It sells software to electric and gas utilities and retailers in North America, Europe, and Asia rather than to consumers, covering energy efficiency and electrification marketplaces, home energy reports, rate engagement, demand response, distributed energy resource management (DERMS), virtual power plants, and a utility data lake with analytics. In the United States value chain Uplight sits on the utility side of the meter as a vendor and orchestration layer between the utility, its customers, and connected devices, and it publicly states support for OpenADR, IEEE 2030.5, Modbus, DNP3 and other SCADA protocols for DER control. Its API posture is honestly closed — a Developer Platform exists and is marketed to utilities and
  ecosystem partners, the documentation portal at docs.uplight.com serves a public landing shell but every Documentation and API Reference path redirects to a ReadMe login, and the production gateway at api.uplight.com answers anonymously only with HTTP 401 and a bearer-token error. No consumer usage-data API, no open market data, no downloadable OpenAPI, and no Green Button or ESPI reference could be found. Uplight is a software vendor, not a regulated data holder, so no consumer data mandate applies to it.
image: https://uplight.com/wp-content/uploads/2019/07/cropped-uplight-icon-1-192x192.png
layout: provider
modified: '2026-07-27'
name: Uplight
nav: Providers
network: true
overview: 'Uplight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Utilities, Electricity, and Gas.


  Uplight''s developer surface includes documentation, API reference, engineering blog, privacy policy, and 24 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 13.2
      score: 15.9
      weight: 0.15
    base: 19.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uplight/uplight-2026-09-02T165035.png
security:
- kind: authentication
  name: Uplight Authentication
  slug: uplight-authentication
  summary_line: http-bearer · 1 scheme
- kind: domain-security
  name: Uplight Domain Security
  slug: uplight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uplight
tags:
- Energy
- United States
- Utilities
- Electricity
- Gas
- Demand Response
- DER
- Grid
- Virtual Power Plant
- DERMS
- Energy Efficiency
- Customer Engagement
website: https://uplight.com/
---
