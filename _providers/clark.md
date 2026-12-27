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
- group: auth
  href: https://artifacts.apis.io/clark/security/clark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clark-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clark.de/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/clark/security/clark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clark.de
- group: company
  title: ''
  type: About
  url: https://www.clark.de/ueber-uns
- group: company
  title: ''
  type: Blog
  url: https://www.clark.de/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clark.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clark.de/agb
- group: commercial
  title: ''
  type: Legal
  url: https://www.clark.de/impressum
- group: auth
  href: https://artifacts.apis.io/clark/well-known/clark-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clark-security.txt
- group: agent
  href: https://artifacts.apis.io/clark/well-known/clark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clark-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/clark/terms/clark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clark/privacy/clark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clark/eligibility/clark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clark-eligibility.yml
created: '2026-07-17'
description: Clark ("Dein Versicherungsmanager") is a Germany-based digital insurance manager that lets consumers view, compare, optimize, and manage all of their insurance policies in one mobile app and web platform. Founded in Frankfurt in 2015, Clark pairs a licensed insurance brokerage with automated tariff comparison across more than 180 insurance providers and free expert consultation, covering health, liability, property, life, mobility, and retirement products. The company operates across Germany, Switzerland, France, and the UK, serves over 700,000 customers, and is backed by venture investors including Lightspeed Venture Partners. Clark exposes no public developer API or developer portal; it is a consumer-facing insurtech rather than an API producer.
image: https://www.clark.de/apple-touch-icon.png
layout: provider
modified: '2026-07-18'
name: Clark
nav: Providers
network: true
overview: 'Clark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Insurance Comparison, and Personal Finance.


  Clark''s developer surface includes engineering blog, legal docs, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.63
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clark/clark-2026-10-11T183930.png
security:
- kind: domain-security
  name: Clark Domain Security
  slug: clark-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clark Vulnerability Disclosure
  slug: clark-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: clark
tags:
- Company
- Insurance
- Insurtech
- Insurance Comparison
- Personal Finance
- Financial Services
- Consumer
- Germany
- Mobile App
website: https://www.clark.de
---
