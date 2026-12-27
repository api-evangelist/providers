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
  url: https://www.highalpha.com
- group: agent
  href: https://artifacts.apis.io/high-alpha/llms/high-alpha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/high-alpha-llms.txt
- group: auth
  href: https://artifacts.apis.io/high-alpha/security/high-alpha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/high-alpha-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.highalpha.com/blog
- group: company
  title: ''
  type: News
  url: https://www.highalpha.com/news
- group: company
  title: ''
  type: About
  url: https://www.highalpha.com/about
- group: other
  title: ''
  type: Team
  url: https://www.highalpha.com/team
- group: other
  title: ''
  type: Portfolio
  url: https://www.highalpha.com/companies
- group: company
  title: ''
  type: Careers
  url: https://talent.highalpha.com/jobs
- group: operate
  title: ''
  type: Support
  url: https://www.highalpha.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highalpha.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/high-alpha/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/highalpha
- group: other
  href: https://artifacts.apis.io/high-alpha/privacy/high-alpha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/high-alpha-privacy-policy.yml
created: '2026-07-17'
description: High Alpha is a venture firm and venture studio based in Indianapolis, Indiana that creates and funds early-stage B2B SaaS companies. Through its Capital arm it makes pre-seed to Series B investments across the United States, and through its Studio it co-founds companies with entrepreneurs, providing design, brand, marketing, recruiting, product design, and go-to-market services. Founded by ExactTarget co-founder and CEO Scott Dorsey along with Eric Tobias, Mike Fitzgerald, and Studio Science founder Kristian Andersen, High Alpha pioneered the venture studio model and publishes the annual SaaS Benchmarks Report. Studio and portfolio companies include Salesloft, Lessonly, Attentive, Logik.ai, LogicGate, Dwolla, Zylo, and project44.
image: https://cdn.prod.website-files.com/6549708e39df0d503dfabcb6/65550610f20c9ee74197eb43_ha-opengraph.webp
layout: provider
modified: '2026-07-19'
name: High Alpha
nav: Providers
network: true
overview: 'High Alpha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Studio, Venture Capital, B2B SaaS, and Startups.


  High Alpha''s developer surface includes engineering blog, product news, support, and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/high-alpha/high-alpha-2026-07-25T221144.png
security:
- kind: domain-security
  name: High Alpha Domain Security
  slug: high-alpha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: high-alpha
tags:
- Company
- Venture Studio
- Venture Capital
- B2B SaaS
- Startups
- Investment
- Enterprise Software
- Indianapolis
website: https://www.highalpha.com
---
