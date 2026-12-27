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
  type: BlogRSS
  url: https://matic.com/feed/
- group: auth
  href: https://artifacts.apis.io/matic/security/matic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/matic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matic/well-known/matic-security.txt
  title: ''
  type: Security
  url: well-known/matic-security.txt
- group: auth
  href: https://artifacts.apis.io/matic/security/matic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matic.com
- group: company
  title: ''
  type: About
  url: https://matic.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://matic.com/blog
- group: company
  title: ''
  type: Partners
  url: https://matic.com/partners
- group: operate
  title: ''
  type: Support
  url: https://matic.com/contact
- group: company
  title: ''
  type: Careers
  url: https://matic.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matic.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.matic.com
- group: agent
  href: https://artifacts.apis.io/matic/well-known/matic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/matic/well-known/matic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/matic-security.txt
- group: commercial
  href: https://artifacts.apis.io/matic/terms/matic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matic/privacy/matic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matic/eligibility/matic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/matic/data-license/matic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/matic-data-license.yml
created: '2026-07-17'
description: 'Matic is a digital insurance marketplace and independent insurance agency that lets consumers compare and buy home, auto, pet, umbrella, jewelry and other personal-lines insurance from a network of 60+ A-rated carriers in one place. Founded in 2014 and headquartered in Columbus, Ohio, Matic is best known for its embedded-insurance model: it integrates insurance shopping into the digital experiences of mortgage lenders, servicers, banks and other financial-services partners so borrowers and account holders can obtain coverage at the point of need. Matic is a licensed agency operating in all 50 states and is backed by investors including Anthemis. It was added to the API Evangelist network as a portfolio-lead stub; this enrichment pass confirms Matic operates as a consumer-facing insurance marketplace with a partner/embedded-insurance business but no publicly documented developer API surface.'
image: https://matic.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Matic
nav: Providers
network: true
overview: 'Matic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Embedded Insurance, and Personal Lines.


  Matic''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 15.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.4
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
screenshot: https://apis.io/screenshots/matic/matic-2026-07-25T230412.png
security:
- kind: domain-security
  name: Matic Domain Security
  slug: matic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Matic Vulnerability Disclosure
  slug: matic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: matic
tags:
- Company
- Insurance
- Insurtech
- Embedded Insurance
- Personal Lines
- Home Insurance
- Auto Insurance
- Marketplace
- Financial Services
website: https://matic.com
---
