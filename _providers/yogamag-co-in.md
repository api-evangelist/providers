---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for YogaMag content and tools as described in the developer guides.
  name: YogaMag API
  slug: yogamag-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/yogamag-co-in/plans/yogamag-co-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yogamag-co-in-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/yogamag-co-in/llms/yogamag-co-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yogamag-co-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/yogamag-co-in/mcp/yogamag-co-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yogamag-co-in-mcp.yml
- group: other
  href: https://artifacts.apis.io/yogamag-co-in/hosts/yogamag-co-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yogamag-co-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/yogamag-co-in/vendors/yogamag-co-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yogamag-co-in-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://yogamag.co.in/tags/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yogamag.co.in/privacy
- group: start
  title: ''
  type: Login
  url: https://yogamag.co.in/login
- group: docs
  title: ''
  type: Documentation
  url: https://yogamag.co.in/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://yogamag.co.in/whats-new
- group: auth
  href: https://artifacts.apis.io/yogamag-co-in/security/yogamag-co-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yogamag-co-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yogamag.co.in/
coverage:
  checked: '2026-11-29'
  detail: Developer guides are HTML pages without a downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://yogamag.co.in/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YogaMag is an English-language yoga magazine based in India, offering guided yoga poses, sequences, breathing techniques, meditation guides, and philosophy articles. The site provides timed routines, sleep and wellness programs, and a growing glossary for practitioners of all levels. It serves a community through regular newsletters and a comprehensive library of yoga content.
image: https://yogamag.co.in/assets/images/og/default-v2-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at yogamag.co.in.
  name: YogaMag MCP Server
  slug: yogamag-co-in-mcp-yml
modified: '2026-11-28'
name: YogaMag
nav: Providers
network: true
overview: 'YogaMag is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Yoga, Health, Wellness, Meditation, and Lifestyle.


  YogaMag''s developer surface includes support, documentation, changelog, and 9 more developer resources.'
plans:
- name: YogaMag Plans Pricing
  plan_count: 4
  slug: yogamag-co-in-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YogaMag Domain Security
  slug: yogamag-co-in-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: yogamag-co-in
tags:
- Yoga
- Health
- Wellness
- Meditation
- Lifestyle
website: https://yogamag.co.in/
---
