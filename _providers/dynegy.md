---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/dynegy/security/dynegy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynegy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dynegy.com
- group: company
  title: ''
  type: Website
  url: https://www.vistracorp.com/
- group: start
  title: ''
  type: Signup
  url: https://www.dynegy.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.dynegy.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dynegy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dynegy.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dynegy
created: '2026-03-24'
description: Dynegy is a retail electric service provider and part of the Vistra Corp family of companies, delivering simple, price-protected retail electricity plans for homes and businesses across the Northeast, Mid-Atlantic, and Midwest, including Ohio, Illinois, and Pennsylvania. No public APIs have been documented for Dynegy.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dynegy.png
layout: provider
modified: '2026-04-28'
name: Dynegy
nav: Providers
network: true
overview: 'Dynegy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electricity, Retail Electric, Utilities, and Vistra.


  Dynegy''s developer surface includes signup flow, support, and 6 more developer resources.'
press:
- date: ''
  title: AEP And Dynegy Complete Ownership Transfer For Co- ...
  url: https://www.prnewswire.com/news-releases/aep-and-dynegy-complete-ownership-transfer-for-co-owned-plants-300454639.html
- date: ''
  title: Merchant M&A Chatter Picks Up With Vistra Reportedly Setting ...
  url: https://www.spglobal.com/market-intelligence/en/news-insights/research/merchant-ma-chatter-picks-up-with-vistra-reportedly-setting-sights-on-dynegy
- date: ''
  title: Dynegy to exit energy trading, but industry rebound seen in ...
  url: https://www.computerworld.com/article/1335982/dynegy-to-exit-energy-trading-but-industry-rebound-seen-in-03.html
- date: ''
  title: Dynegy Inc.
  url: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-17744
- date: ''
  title: AI + EV = Can Utilities Generate Enough Power?
  url: https://gabelli.com/research/ai-ev-can-utilities-generate-enough-power/
random_paper: 16
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dynegy/dynegy-2026-06-20T180344.png
security:
- kind: domain-security
  name: Dynegy Domain Security
  slug: dynegy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dynegy
tags:
- Energy
- Electricity
- Retail Electric
- Utilities
- Vistra
- Fortune 1000
website: https://www.dynegy.com
---
