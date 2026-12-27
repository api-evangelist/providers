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
  href: https://artifacts.apis.io/tomo-guides/security/tomo-guides-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomo-guides-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomo.com/
- group: company
  title: ''
  type: Blog
  url: https://tomo.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://tomo.com/mortgage/faq
- group: start
  title: ''
  type: SignUp
  url: https://tomo.com/mortgage/app/preapproval
created: '2026-07-17'
description: Tomo Guides is the home-buying guide and educational content produced by Tomo Mortgage (tomo.com), a consumer digital mortgage lender backed by a16z. Tomo offers home purchase mortgages and refinancing with $0 lender fees and rates advertised at roughly 0.25% below the market median, alongside its TrueRate tool that shows a fair rate before applying and state-by-state interest-rate pages. The "Guides" surface is Tomo's home-buying-guide blog content aimed at first-time and repeat buyers, not a developer product. As of this enrichment pass Tomo publishes no public developer API, OpenAPI definition, developer portal, documentation site, or .well-known metadata; the company's web presence is entirely consumer-facing. This profile was surfaced as an a16z portfolio company and is retained as a company record with no API artifacts.
image: https://tomo.com/mortgage/social-card-large.png
layout: provider
modified: '2026-07-21'
name: Tomo Guides
nav: Providers
network: true
overview: 'Tomo Guides is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Fintech, Real Estate, and Home Buying.


  Tomo Guides'' developer surface includes engineering blog, signup flow, and 3 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tomo-guides/tomo-guides-2026-09-02T163857.png
security:
- kind: domain-security
  name: Tomo Guides Domain Security
  slug: tomo-guides-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tomo-guides
tags:
- Company
- Mortgage
- Fintech
- Real Estate
- Home Buying
- Lending
- Home Loans
- Refinance
website: https://tomo.com/
---
