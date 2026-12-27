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
  url: https://www.propel.app/
- group: company
  title: ''
  type: Blog
  url: https://www.propel.app/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.propel.app/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propel.app/propel/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propel.app/propel/en/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.propel.app/
- group: auth
  href: https://artifacts.apis.io/propel/well-known/propel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/propel-security.txt
- group: agent
  href: https://artifacts.apis.io/propel/well-known/propel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/propel/security/propel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/propel-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.propel.app/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/propel/security/propel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propel-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/propel/terms/propel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/propel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/propel/privacy/propel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/propel/eligibility/propel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/propel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/propel/ai-preferences/propel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/propel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/propel/data-license/propel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/propel-data-license.yml
created: '2026-07-17'
description: Propel, Inc. is a Brooklyn-based fintech company, founded in 2014, that builds financial tools for Americans with low income. Its free consumer app, Providers (formerly Fresh EBT), is used by more than five million people each month to check their SNAP/EBT balances instantly across 49 states, Washington D.C., and U.S. territories, secure their benefits card with locking and fraud monitoring, find exclusive offers and discounts on groceries, phone plans, internet, utilities, and healthcare, receive alerts about benefit policy changes, browse local job and gig-work listings, and predict deposit dates. Propel is a consumer-facing mobile product and does not publish a public developer API, SDK, or developer portal; it operates a public status page and a signed RFC 9116 security.txt for coordinated vulnerability disclosure. The company is backed by Andreessen Horowitz (a16z), Nyca Partners, Kleiner Perkins, JPMorgan Chase, Salesforce Ventures, the Financial Health Network, and Flourish
  Ventures.
image: https://www.propel.app/favicon.ico
layout: provider
modified: '2026-07-20'
name: Propel
nav: Providers
network: true
overview: 'Propel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Government Benefits, and SNAP.


  Propel''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 15.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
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
    discoverability: 48.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/propel/propel-2026-09-02T152149.png
security:
- kind: domain-security
  name: Propel Domain Security
  slug: propel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Propel Vulnerability Disclosure
  slug: propel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: propel
tags:
- Company
- Fintech
- Financial Services
- Government Benefits
- SNAP
- EBT
- Consumer Finance
- Mobile App
- Financial Health
website: https://www.propel.app/
---
