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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/marine-layer/llms/marine-layer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marine-layer-llms.txt
- group: agent
  href: https://artifacts.apis.io/marine-layer/well-known/marine-layer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marine-layer-well-known.yml
- group: other
  href: https://artifacts.apis.io/marine-layer/hosts/marine-layer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marine-layer-hosts.yml
- group: other
  href: https://artifacts.apis.io/marine-layer/vendors/marine-layer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marine-layer-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.marinelayer.com/blogs/blog/register-to-vote-in-a-marine-layer-store
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marinelayer.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.marinelayer.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://www.marinelayer.com/blogs/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/marine-layer/security/marine-layer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marine-layer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marinelayer.com/
coverage:
  checked: '2026-12-15'
  detail: Marine Layer is a clothing retailer with no public developer program or API.
  evidence:
  - status: 200
    url: https://www.marinelayer.com
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: 'Marine Layer is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.marinelayer.com/cdn/shop/files/SEO_Image_1_146cbfeb-9f37-42a5-92d3-49cc8d7160b3.jpg?crop=center&height=630&v=1794617074&width=1200
layout: provider
modified: '2026-12-15'
name: Marine Layer
nav: Providers
network: true
overview: 'Marine Layer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Marine Layer''s developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 8.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marine Layer Domain Security
  slug: marine-layer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marine-layer
tags:
- Company
website: https://www.marinelayer.com/
---
