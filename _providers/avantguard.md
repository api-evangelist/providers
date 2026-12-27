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
api_count: 1
apis:
- description: API services offered by AvantGuard
  name: AvantGuard API
  slug: avantguard-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.avantguardinc.com/blog-feed.xml
- group: agent
  href: https://artifacts.apis.io/avantguard/llms/avantguard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avantguard-llms.txt
- group: other
  href: https://artifacts.apis.io/avantguard/hosts/avantguard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avantguard-hosts.yml
- group: other
  href: https://artifacts.apis.io/avantguard/vendors/avantguard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avantguard-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.avantguardinc.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.avantguardinc.com/news/categories/blog
- group: auth
  href: https://artifacts.apis.io/avantguard/security/avantguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avantguard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avantguardinc.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.avantguardinc.com/mcp
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: AvantGuard is a Cornell University‑based spin‑out developing antimicrobial technologies to combat Candida auris and other pathogens. The company leverages N‑halamine chemistry to create surface‑protecting solutions for healthcare, consumer, and industrial markets, aiming to reduce reliance on traditional antibiotics. Founded in 2018 as Halomine, AvantGuard has secured multiple NIH grants and a $1.7 M seed round to advance its decolonization platform.
image: https://static.wixstatic.com/media/54e09a_1fa6b9cb133e4576a48ea7e52b0eb5b6~mv2.jpg/v1/fill/w_1800,h_1134,al_c/54e09a_1fa6b9cb133e4576a48ea7e52b0eb5b6~mv2.jpg
layout: provider
modified: '2026-10-06'
name: AvantGuard
nav: Providers
network: true
overview: 'AvantGuard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Antimicrobial, Biotechnology, Healthcare, and Startups.


  AvantGuard''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avantguard/avantguard-2026-10-11T101046.png
security:
- kind: domain-security
  name: AvantGuard Domain Security
  slug: avantguard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avantguard
tags:
- Company
- Antimicrobial
- Biotechnology
- Healthcare
- Startups
website: https://www.avantguardinc.com/
---
