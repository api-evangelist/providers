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
- group: other
  href: https://artifacts.apis.io/youshd/hosts/youshd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/youshd-hosts.yml
- group: auth
  href: https://artifacts.apis.io/youshd/security/youshd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youshd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.youshd.com/
coverage:
  checked: '2026-12-24'
  detail: youshd.com and www.youshd.com answer Cloudflare 522 (origin unreachable) on every path, Wayback shows the same 522 since 2025-09-24 and a last live WordPress consumer page on 2024-03-03 with no developer or API surface.
  evidence:
  - status: 522
    url: https://www.youshd.com/
  - status: 522
    url: https://youshd.com/
  - status: 522
    url: https://www.youshd.com/robots.txt
  reason: defunct
  state: none
created: '2026-12-24'
description: Youshd (styled YouShd) was a social commerce platform for shoppers and creators, backed by Accel's Atoms program in 2022, whose site promised 'Shop. Post. Earn. Get paid to post about the brands you love', paying users to post about brands they bought from. Its WordPress marketing site at youshd.com last served a page in March 2024 and has answered only Cloudflare 522 (origin unreachable) since at least September 2025; it never published a public API, developer documentation or machine-readable contract.
layout: provider
modified: '2026-12-24'
name: Youshd
nav: Providers
network: true
overview: Youshd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Commerce, Creator Economy, Influencer Marketing, and E-Commerce.
random_paper: 28
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Youshd Domain Security
  slug: youshd-domain-security
  summary_line: TLSv1.3
slug: youshd
tags:
- Company
- Social Commerce
- Creator Economy
- Influencer Marketing
- E-Commerce
- Defunct
website: https://www.youshd.com/
---
