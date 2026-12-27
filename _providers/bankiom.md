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
  type: Blog
  url: https://bankiom.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.bankiom.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankiom.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankiom.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:puravida@bankiom.com
- group: auth
  href: https://artifacts.apis.io/bankiom/security/bankiom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankiom-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bankiom/terms/bankiom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankiom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankiom/privacy/bankiom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankiom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bankiom/eligibility/bankiom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bankiom-eligibility.yml
created: '2026-07-17'
description: Bankiom is a Dubai-based consumer fintech founded in 2018 by Danny Abla. It began as a UAE/GCC lifestyle neobank offering free virtual prepaid Mastercard cards, multi-bank account aggregation, spending insights, and instant peer transfers through a mobile app across the UAE, Saudi Arabia, Bahrain, Kuwait, and Oman. Bankiom has since repositioned as an autonomous AI money agent that securely connects to a user's bank, audits roughly 90 days of transactions, and surfaces the fees, interest, unused rewards, forgotten subscriptions, and expiring loyalty points a customer should not be paying, charging only a capped share of verified savings. It is a consumer-facing application and does not publish a public developer API, SDKs, or developer portal at this time.
image: https://www.bankiom.com/favicon.png
layout: provider
modified: '2026-10-06'
name: Bankiom
nav: Providers
network: true
overview: 'Bankiom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Neobank, and Personal Finance.


  Bankiom''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bankiom/bankiom-2026-07-25T202348.png
security:
- kind: domain-security
  name: Bankiom Domain Security
  slug: bankiom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bankiom
tags:
- Company
- Fintech
- Banking
- Neobank
- Personal Finance
- AI Agents
- Payments
- United Arab Emirates
- GCC
website: https://www.bankiom.com
---
