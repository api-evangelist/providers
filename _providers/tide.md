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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.tide.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tide.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.tide.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.tide.co/help-centre/
- group: start
  title: ''
  type: SignUp
  url: https://web.tide.co/sign-up/
- group: start
  title: ''
  type: Login
  url: https://web.tide.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tide.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tide.co/terms/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tide.co/
- group: design
  href: https://artifacts.apis.io/tide/lifecycle/tide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tide-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tide.co/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/tide/security/tide-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tide-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tide/security/tide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tide-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tide/well-known/tide-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tide-security.txt
- group: agent
  href: https://artifacts.apis.io/tide/well-known/tide-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tide-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tide/llms/tide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tide-llms.txt
- group: other
  href: https://artifacts.apis.io/tide/privacy/tide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tide/eligibility/tide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tide-eligibility.yml
created: '2026-07-17'
description: Tide is a UK business finance and administration platform ("built by business owners for business owners") serving over two million small businesses, sole traders, freelancers, and limited companies. It combines a business current account (an e-money account powered by ClearBank), expense cards, invoicing and payment tools (Tap to Pay, card readers, QR codes, payment links), MTD-ready accounting and admin, business credit and finance (loans, asset finance, invoice finance), company formation, and business insurance. Tide is authorised and regulated in relation to its regulated activities by the UK Financial Conduct Authority. Tide was surfaced as a portfolio company of Anthemis, Creandum, and Speedinvest. It does not currently publish a public developer API or developer portal; "Open Banking" is offered as a consumer product feature.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tide.png
layout: provider
modified: '2026-07-21'
name: Tide
nav: Providers
network: true
overview: 'Tide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Business Banking, Payments, and Small Business.


  Tide''s developer surface includes pricing, engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 16.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tide/tide-2026-09-02T163723.png
security:
- kind: domain-security
  name: Tide Domain Security
  slug: tide-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tide Vulnerability Disclosure
  slug: tide-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tide
tags:
- Company
- Fintech
- Business Banking
- Payments
- Small Business
- Accounting
- Invoicing
- United Kingdom
website: https://www.tide.co/
---
