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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sharebite/security/sharebite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sharebite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sharebite/security/sharebite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharebite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharebite.com/
- group: operate
  title: ''
  type: Support
  url: https://sharebite.com/support
- group: company
  title: ''
  type: Blog
  url: https://sharebite.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://sharebite.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.sharebite.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharebite.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharebite.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://sharebite.com/cookie-policy
- group: company
  title: ''
  type: Press
  url: https://sharebite.com/press
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sharebite.com/
- group: agent
  href: https://artifacts.apis.io/sharebite/llms/sharebite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharebite-llms.txt
- group: design
  href: https://artifacts.apis.io/sharebite/lifecycle/sharebite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sharebite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sharebite/conformance/sharebite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharebite-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sharebite.com/
- group: auth
  href: https://artifacts.apis.io/sharebite/security/sharebite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sharebite-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.sharebite.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/sharebite_stock/
- group: commercial
  href: https://artifacts.apis.io/sharebite/terms/sharebite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sharebite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sharebite/privacy/sharebite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sharebite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sharebite/compliance/sharebite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sharebite-compliance.yml
- group: other
  href: https://artifacts.apis.io/sharebite/eligibility/sharebite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sharebite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sharebite/ai-preferences/sharebite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sharebite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sharebite/data-license/sharebite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sharebite-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Sharebite markets enterprise API integration (its Envoy partner listing syncs office attendance data into meal programs) but publishes no developer surface at all — /developers, /docs, /api and /integrations all 404, none of the 441 URLs in its sitemap is a developer page, api./docs./developers.sharebite.com do not resolve, and the only stated route to an integration is the contact-sales form at /get-started.
  evidence:
  - status: 404
    url: https://sharebite.com/developers
  - status: 404
    url: https://sharebite.com/api
  - status: 200
    url: https://sharebite.com/sitemap.xml
  - status: 200
    url: https://sharebite.com/get-started
  - status: 403
    url: https://app.sharebite.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: 'Sharebite, Inc. is a New York City-based corporate meal benefits platform, founded in 2016 by Dilip Rao and Mohsin Memon, that lets employers fund and administer employee food programs across office, hybrid, and fully remote workforces in the United States, Canada, and the United Kingdom. Its products are Sharebite Passport (a programmatic virtual meal card usable anywhere Visa or Mastercard is accepted, with per-employee budgets and geographic and time-of-day ordering rules), Sharebite Stations (curated group ordering for office teams), Corporate Catering, and Engage. Every meal ordered on the platform triggers a donated meal through Feeding America and City Harvest partnerships — more than 15 million meals to date. Sharebite publishes a SafeBase/Drata trust center naming SOC 2, PCI DSS, GDPR and CCPA posture, a public status page, and an llms.txt, but it operates no public developer portal: the enterprise integration surface it markets (including a partner integration with
  Envoy that syncs office attendance data) is reachable only through its contact-sales flow.'
image: https://cdn.prod.website-files.com/679129c320865ab5a29b412c/68d703a414c41ace6156ac22_sharebite-homepage-og.png
layout: provider
modified: '2026-08-05'
name: Sharebite
nav: Providers
network: true
overview: 'Sharebite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Employee Benefits, Corporate Meal Benefits, and Human Resources.


  Sharebite''s developer surface includes support, engineering blog, signup flow, and 22 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sharebite/sharebite-2026-09-02T155112.png
security:
- kind: domain-security
  name: Sharebite Domain Security
  slug: sharebite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sharebite Vulnerability Disclosure
  slug: sharebite-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Sharebite Trust Center
  slug: sharebite-trust-center
  summary_line: SOC 2, PCI DSS, GDPR, CCPA
slug: sharebite
tags:
- Company
- Food
- Employee Benefits
- Corporate Meal Benefits
- Human Resources
- Workplace
- Food Delivery
- Catering
- Prepaid Cards
- Food Tech
- Software-as-a-Service
website: https://sharebite.com/
---
