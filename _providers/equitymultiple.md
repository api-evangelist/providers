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
- group: agent
  href: https://artifacts.apis.io/equitymultiple/llms/equitymultiple-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equitymultiple-llms.txt
- group: auth
  href: https://artifacts.apis.io/equitymultiple/well-known/equitymultiple-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/equitymultiple-help-security.txt
- group: agent
  href: https://artifacts.apis.io/equitymultiple/well-known/equitymultiple-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equitymultiple-well-known.yml
- group: other
  href: https://artifacts.apis.io/equitymultiple/hosts/equitymultiple-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equitymultiple-hosts.yml
- group: other
  href: https://artifacts.apis.io/equitymultiple/vendors/equitymultiple-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equitymultiple-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equitymultiple.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.equitymultiple.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.equitymultiple.com/users/signup/start
- group: auth
  title: ''
  type: Security
  url: https://equitymultiple.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equitymultiple.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://equitymultiple.com/team
- group: company
  title: ''
  type: Blog
  url: https://equitymultiple.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.equitymultiple.com/en/articles/7861400-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.equitymultiple.com/
- group: auth
  href: https://artifacts.apis.io/equitymultiple/security/equitymultiple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equitymultiple-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equitymultiple.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://equitymultiple.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: EquityMultiple is a modern real estate investment platform that provides accredited investors access to diversified private‑market commercial real estate opportunities. Through a technology‑driven marketplace, it streamlines due‑diligence, investment execution, and ongoing portfolio management, enabling investors to build wealth with as little as $5,000. The company emphasizes transparency, rigorous asset selection, and investor education, positioning itself as a bridge between institutional‑grade real‑estate assets and individual investors seeking higher returns beyond traditional stocks and bonds.
layout: provider
modified: '2026-12-01'
name: EQUITYMULTIPLE
nav: Providers
network: true
overview: 'EQUITYMULTIPLE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Investment, Crowdfunding, Accredited Investors, and Financial Services.


  EQUITYMULTIPLE''s developer surface includes support, signup flow, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EQUITYMULTIPLE Domain Security
  slug: equitymultiple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: equitymultiple
tags:
- Real Estate
- Investment
- Crowdfunding
- Accredited Investors
- Financial Services
website: https://equitymultiple.com/
---
