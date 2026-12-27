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
- group: company
  title: ''
  type: Website
  url: https://www.habitto.com/
- group: company
  title: ''
  type: About
  url: https://www.habitto.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.habitto.com/blogs/
- group: company
  title: ''
  type: Newsroom
  url: https://www.habitto.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://www.habitto.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.habitto.com/policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.habitto.com/policies/
- group: auth
  href: https://artifacts.apis.io/habitto/security/habitto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habitto-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://jp.linkedin.com/company/habittojp
- group: other
  title: ''
  type: X
  url: https://x.com/habitto_jp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/habitto_japan/
created: '2026-07-17'
description: Habitto is a Tokyo-based fintech company building a mobile financial wellness app for the Japanese market under the banner お金の新習慣 ("new money habits"). The app pairs a high-yield savings account and a cashback debit card with access to human financial advisors who help users save, grow, and protect their money. Habitto is backed by the fintech-focused venture investors Anthemis and QED Investors. This API Evangelist profile has been enriched with company identity, website link properties, and a domain-security probe; Habitto is a consumer-facing product and publishes no public developer API, SDKs, or API documentation.
image: https://www.habitto.com/images/home/footer-logo.svg
layout: provider
modified: '2026-07-19'
name: Habitto
nav: Providers
network: true
overview: 'Habitto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Savings Account, and Debit Cards.


  Habitto''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/habitto/habitto-2026-07-25T220514.png
security:
- kind: domain-security
  name: Habitto Domain Security
  slug: habitto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: habitto
tags:
- Company
- Fintech
- Banking
- Savings Account
- Debit Cards
- Financial Advisory
- Personal Finance
- Mobile Banking
- Japan
website: https://www.habitto.com/
---
