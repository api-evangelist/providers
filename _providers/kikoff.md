---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: Unified REST API for embedding credit-building infrastructure, covering member enrollment, tradeline furnishing to the credit bureaus, and dispute status. Access is gated behind a demo/onboarding proc
  name: Kikoff Enterprise API
  slug: kikoff-enterprise-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/kikoff/security/kikoff-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kikoff-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://kikoff.com/vulnerability-disclosure-policy.pdf
- group: auth
  href: https://artifacts.apis.io/kikoff/security/kikoff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kikoff-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kikoff/well-known/kikoff-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kikoff-security.txt
- group: agent
  href: https://artifacts.apis.io/kikoff/well-known/kikoff-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kikoff-well-known.yml
- group: design
  href: https://artifacts.apis.io/kikoff/lifecycle/kikoff-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kikoff-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kikoff.com
- group: company
  title: ''
  type: Website
  url: https://kikoff.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.kikoff.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://kikoff.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://kikoff.com/frequently-asked-questions
- group: operate
  title: ''
  type: Support
  url: https://kikoff.com/contact-us
- group: start
  title: ''
  type: GettingStarted
  url: https://kikoff.com/how-kikoff-works
- group: start
  title: ''
  type: SignUp
  url: https://kikoff.com/signup
- group: start
  title: ''
  type: Login
  url: https://kikoff.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kikoff.com/terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kikoff.com/privacy-policy.pdf
- group: commercial
  href: https://artifacts.apis.io/kikoff/terms/kikoff-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kikoff-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kikoff/privacy/kikoff-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kikoff-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kikoff/eligibility/kikoff-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kikoff-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kikoff/ai-preferences/kikoff-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kikoff-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kikoff/data-license/kikoff-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kikoff-data-license.yml
created: '2026-07-17'
description: Kikoff is a San Francisco-based consumer fintech, founded in 2019, that helps people build and repair credit. Its products include a Credit Account that furnishes tradelines to all three bureaus (Equifax, Experian, TransUnion), rent and bill reporting, credit monitoring and disputes, an AI Debt Negotiator, the Fynn AI credit coach, and an invite-only secured credit card, sold across Basic, Premium, and Ultimate subscription tiers. Kikoff Enterprise exposes a unified REST API covering member enrollment, tradeline furnishing, and dispute status so businesses can embed credit-building infrastructure. Backed by GGV Capital and Lightspeed Venture Partners.
image: https://cdn.prod.website-files.com/6917adb812aab3b38f8a8547/69f8d983cdfd88f45bb3d46b_kikoff_website%20preview%20(1).png
layout: provider
modified: '2026-07-19'
name: Kikoff
nav: Providers
network: true
overview: 'Kikoff is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit, Credit Building, and Credit Reporting.


  Kikoff''s developer surface includes engineering blog, pricing, support, getting-started guide, signup flow, and 17 more developer resources.'
random_paper: 34
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 25.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kikoff/kikoff-2026-07-25T223738.png
security:
- kind: domain-security
  name: Kikoff Domain Security
  slug: kikoff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kikoff Vulnerability Disclosure
  slug: kikoff-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kikoff
tags:
- Company
- Fintech
- Credit
- Credit Building
- Credit Reporting
- Consumer Finance
- Personal Finance
- Lending
website: https://kikoff.com/
---
