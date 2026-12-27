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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rebellyous-foods/llms/rebellyous-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebellyous-foods-llms.txt
- group: other
  href: https://artifacts.apis.io/rebellyous-foods/hosts/rebellyous-foods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rebellyous-foods-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rebellyous-foods/security/rebellyous-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebellyous-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rebellyous.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rebellyous.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rebellyous.com/feed/rss2
- group: operate
  title: ''
  type: Support
  url: https://www.rebellyous.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebellyous.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rebellyous.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rebellyousfoods/
coverage:
  checked: '2026-12-23'
  detail: Rebellyous Foods is a Seattle plant-based chicken manufacturer whose Duda-hosted site (about, our-tech, foodservice, schools, newsroom, privacy, accessibility) names no API, developer docs, SDK or MCP surface, and api.rebellyous.com does not resolve.
  evidence:
  - status: 200
    url: https://www.rebellyous.com/
  - status: 200
    url: https://www.rebellyous.com/sitemap.xml
  - status: 200
    url: https://www.rebellyous.com/llms.txt
  - status: 200
    url: https://www.rebellyous.com/our-tech
  - status: 403
    url: https://rebellyous.com/mcp
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Rebellyous Foods (Seattle Food Tech, Inc. dba Rebellyous Foods) is a Seattle-based, Y Combinator-backed maker of plant-based chicken - nuggets, patties, tenders and popcorn chicken - sold into K-12 schools, foodservice and retail. Founded by aerospace engineer Christie Lagally, it builds its own patented production system, the Mock Three, engineered for plant-based protein. It is a food manufacturer and publishes no public API or developer program.
image: https://irp.cdn-website.com/1fbfff65/dms3rep/multi/opt/no-harm-no-fowl-1920w.jpg
layout: provider
modified: '2026-12-23'
name: Rebellyous Foods
nav: Providers
network: true
overview: 'Rebellyous Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Plant-Based Food, Alternative Protein, and Food Technology.


  Rebellyous Foods'' developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: Rebellyous Foods Plans Pricing
  plan_count: 0
  slug: rebellyous-foods-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rebellyous Foods Rate Limits
  slug: rebellyous-foods-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rebellyous Foods Domain Security
  slug: rebellyous-foods-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rebellyous-foods
tags:
- Company
- Food
- Plant-Based Food
- Alternative Protein
- Food Technology
- Food Service
- Manufacturing
website: https://www.rebellyous.com/
---
