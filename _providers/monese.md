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
  url: https://monese.com
- group: company
  title: ''
  type: Blog
  url: https://monese.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://monese.com/our-pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monese.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monese.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.monese.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monese.com
- group: auth
  href: https://artifacts.apis.io/monese/security/monese-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monese-domain-security.yml
- group: other
  href: https://artifacts.apis.io/monese/privacy/monese-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monese-privacy-policy.yml
created: '2026-07-17'
description: Monese is a London-founded fintech that provides mobile money accounts to consumers across Europe. Operating as a licensed Electronic Money Institution (EMI) rather than a traditional bank, Monese lets over two million users open an account in minutes and then spend, send, and save money directly from a smartphone app. Its product surface covers multi-currency and local accounts, international money transfers, physical and virtual debit cards, budgeting and savings tools, and credit-building features. Monese is a consumer-facing mobile application and does not publish a public developer API, developer portal, or API documentation as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monese.png
layout: provider
modified: '2026-07-20'
name: Monese
nav: Providers
network: true
overview: 'Monese is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Payments, and Mobile.


  Monese''s developer surface includes engineering blog, pricing, support, and 6 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monese/monese-2026-08-07T184151.png
security:
- kind: domain-security
  name: Monese Domain Security
  slug: monese-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: monese
tags:
- Company
- Fintech
- Banking
- Payments
- Mobile
- Money Transfer
- Digital Banking
- Europe
website: https://monese.com
---
