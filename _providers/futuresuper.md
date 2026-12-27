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
  href: https://artifacts.apis.io/futuresuper/llms/futuresuper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futuresuper-llms.txt
- group: other
  href: https://artifacts.apis.io/futuresuper/hosts/futuresuper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futuresuper-hosts.yml
- group: other
  href: https://artifacts.apis.io/futuresuper/vendors/futuresuper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futuresuper-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.futuresuper.com.au/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.futuresuper.com.au/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.futuresuper.com.au/tag/news
- group: company
  title: ''
  type: Blog
  url: https://www.futuresuper.com.au/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/futuresuper
- group: auth
  href: https://artifacts.apis.io/futuresuper/security/futuresuper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futuresuper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.futuresuper.com.au/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.futuresuper.com.au/
  - status: 403
    url: https://equityzen.com/company/futuresuper
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Future Super is an Australian superannuation fund focused on sustainable investing. It directs members' retirement savings toward companies and projects that support long‑term environmental and social outcomes, excluding weapons, fossil fuels and gambling. The fund offers multiple risk‑growth options, provides transparent performance data, and engages members through education resources and impact‑screening strategies.
image: https://www.datocms-assets.com/117052/1778554320-sustainable-gif.gif?auto=format&fit=max&w=1200
layout: provider
modified: '2026-12-02'
name: Futuresuper
nav: Providers
network: true
overview: 'Futuresuper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Superannuation, Sustainable Investing, Australia, and Retirement.


  Futuresuper''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/futuresuper/futuresuper-2026-12-08T211145.png
security:
- kind: domain-security
  name: Futuresuper Domain Security
  slug: futuresuper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: futuresuper
tags:
- Finance
- Superannuation
- Sustainable Investing
- Australia
- Retirement
website: https://www.futuresuper.com.au/
---
