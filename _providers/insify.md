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
  href: https://artifacts.apis.io/insify/security/insify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insify.com/
- group: company
  title: ''
  type: Blog
  url: https://www.insify.nl/blog
- group: operate
  title: ''
  type: Support
  url: https://www.insify.nl/contact/
- group: start
  title: ''
  type: SignUp
  url: https://shop.insify.nl/
- group: start
  title: ''
  type: Login
  url: https://my.insify.nl/login
- group: commercial
  title: ''
  type: Pricing
  url: https://aov.insify.nl/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.insify.nl/voorwaarden/algemene-voorwaarden/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insify.nl/voorwaarden/privacybeleid
- group: commercial
  href: https://artifacts.apis.io/insify/terms/insify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insify/privacy/insify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insify/eligibility/insify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insify-eligibility.yml
created: '2026-07-17'
description: Insify is a Dutch insurtech offering fully digital business insurance for freelancers, self-employed professionals (ZZP'ers) and small-to-medium enterprises in the Netherlands. Its online-first product line covers disability/income protection (arbeidsongeschiktheid, AOV), professional liability (beroepsaansprakelijkheid, BAV), business liability (bedrijfsaansprakelijkheid, AVB), business inventory and goods, electronics, in-vehicle equipment and auto cover, sold and managed entirely online with no setup, advisory or cancellation fees and daily cancellation. Serving more than 40,000 entrepreneurs across professions from IT and photography to care and construction, Insify pairs instant quoting and fast claims with AI-assisted guidance (SmartGuide). Backed by Accel, the company is tracked in the API Evangelist network as an insurance-tech provider profile; it is a consumer-facing insurer and does not currently publish a public developer API surface.
image: https://www.insify.nl/og-image.jpg
layout: provider
modified: '2026-07-19'
name: Insify
nav: Providers
network: true
overview: 'Insify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance Tech, Insurance, Business Insurance, and Freelancers.


  Insify''s developer surface includes engineering blog, support, signup flow, pricing, and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insify/insify-2026-07-25T222531.png
security:
- kind: domain-security
  name: Insify Domain Security
  slug: insify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: insify
tags:
- Company
- Insurance Tech
- Insurance
- Business Insurance
- Freelancers
- Self-Employed
- Small Business
- Netherlands
- Liability Insurance
- Disability Insurance
website: https://insify.com/
---
