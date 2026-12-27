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
- group: other
  href: https://artifacts.apis.io/sana-benefits/hosts/sana-benefits-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sana-benefits-hosts.yml
- group: other
  href: https://artifacts.apis.io/sana-benefits/vendors/sana-benefits-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sana-benefits-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.sanabenefits.com/
- group: auth
  href: https://artifacts.apis.io/sana-benefits/security/sana-benefits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sana-benefits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sanabenefits.com/
- group: company
  title: ''
  type: About
  url: https://www.sanabenefits.com/who-we-are/
- group: company
  title: ''
  type: Blog
  url: https://www.sanabenefits.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sanabenefits.com/feed/
- group: company
  title: ''
  type: Press
  url: https://www.sanabenefits.com/press/
- group: operate
  title: ''
  type: Support
  url: https://help.sanabenefits.com/hc/en-us
- group: other
  title: ''
  type: SignIn
  url: https://secure.sanabenefits.com/
- group: company
  title: ''
  type: Partners
  url: https://www.sanabenefits.com/sana-partners/
- group: operate
  title: ''
  type: Contact
  url: https://www.sanabenefits.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sanabenefits.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sanabenefits.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sana-benefits/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sanabenefits
- group: start
  title: ''
  type: Login
  url: https://secure.sanabenefits.com/
- group: commercial
  title: ''
  type: Plans
  url: https://www.sanabenefits.com/plans/
- group: operate
  title: ''
  type: FAQ
  url: https://www.sanabenefits.com/employer-faqs/
- group: docs
  title: ''
  type: Guides
  url: https://www.sanabenefits.com/guides/
- group: other
  title: ''
  type: Testimonials
  url: https://www.sanabenefits.com/testimonials/
- group: company
  title: ''
  type: Careers
  url: https://www.sanabenefits.com/careers/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.sanabenefits.com/notice-of-privacy-practices/
- group: auth
  title: ''
  type: Compliance
  url: https://www.sanabenefits.com/notice-of-privacy-practices/
- group: design
  href: https://artifacts.apis.io/sana-benefits/conformance/sana-benefits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sana-benefits-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sana-benefits/terms/sana-benefits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sana-benefits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sana-benefits/privacy/sana-benefits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sana-benefits-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sana-benefits/eligibility/sana-benefits-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sana-benefits-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sana-benefits/ai-preferences/sana-benefits-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sana-benefits-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sana-benefits/data-license/sana-benefits-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sana-benefits-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.sanabenefits.com/mcp
  - status: 200
    url: https://www.sanabenefits.com/
  reason: no-developer-program
  state: none
created: '2026-07-25'
description: 'Sana Benefits is an Austin, Texas health benefits company founded in 2017 that sells level-funded and self-funded small-group health plans to small and midsize employers in the United States, bundling medical, dental and vision coverage with Sana Care, its in-house virtual-first primary care and care navigation service. Sana distributes almost entirely through licensed benefits brokers, underwrites and administers the plan itself with stop-loss insurance included, and prices provider claims off a reference-based percentage of the Medicare fee schedule. State landing pages confirm sales in Texas, Arizona, Illinois, Indiana, Kentucky, Ohio, Oklahoma, Virginia, Wisconsin and Alabama. Its API posture is closed: as of July 2026 Sana publishes no public developer portal, no API reference, no OpenAPI or Postman artifacts, no GraphQL surface and no webhook or event catalog. The developer.*, developers.*, docs.* and api.* subdomains do not resolve, and every /developers, /api, /developer,
  /partners and /integrations path on sanabenefits.com returns 404. The only machine surface is secure.sanabenefits.com, a login-walled JSON application serving the member, employer and broker dashboards; its /openapi.json and /swagger.json paths answer 401 login_required, confirming an internal-only API. No ACORD, AL3, IVANS, NGDS or X12 834 reference appears anywhere in public marketing or FAQ content. Quoting is a human broker workflow — "rates in 48 hours" from a web form — not an API. This is a partner-gated, broker-mediated benefits carrier with zero public self-serve API surface, which is the typical posture for the US benefits-admin tier in a market with no open-insurance mandate.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Sana Benefits
nav: Providers
network: true
overview: 'Sana Benefits is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Health Insurance, Employee Benefits, and Benefits Administration.


  Sana Benefits'' developer surface includes documentation, engineering blog, support, FAQ, privacy policy, and 26 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    base: 20.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sana-benefits/sana-benefits-2026-09-02T154347.png
security:
- kind: domain-security
  name: Sana Benefits Domain Security
  slug: sana-benefits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sana-benefits
tags:
- Insurance
- United States
- Health Insurance
- Employee Benefits
- Benefits Administration
- Small Business
- Level-Funded Plans
- Insurtech
- Brokerage
- Virtual Primary Care
website: https://www.sanabenefits.com/
---
