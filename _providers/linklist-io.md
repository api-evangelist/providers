---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: LinkList provides a platform that curates and serves source collections to AI agents via MCP protocol.
  name: LinkList API
  slug: linklist-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/linklist-io/plans/linklist-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linklist-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/linklist-io/llms/linklist-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linklist-io-llms.txt
- group: other
  href: https://artifacts.apis.io/linklist-io/hosts/linklist-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linklist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/linklist-io/vendors/linklist-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linklist-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://linklist.io/pricing
- group: auth
  href: https://artifacts.apis.io/linklist-io/security/linklist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linklist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linklist.io/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only a pricing page is available.
  evidence:
  - status: 200
    url: https://linklist.io/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LinkList, operated by TrueStandard Labs LLC in Texas, United States, provides a platform that curates and serves source collections to AI agents over the MCP protocol. Users can add trusted web pages, create collections, and query them via supported agents like Claude Code, Claude Desktop, and Cursor. The service offers a free tier with 100 queries per day and a Pro tier with higher limits, emphasizing privacy and control over source data.
image: https://linklist.io/og-default.png
layout: provider
modified: '2026-11-17'
name: TrueStandard Labs
nav: Providers
network: true
overview: 'TrueStandard Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data, Platform, MCP, and Collection.


  TrueStandard Labs'' developer surface includes pricing and 6 more developer resources.'
plans:
- name: TrueStandard Labs Plans Pricing
  plan_count: 3
  slug: linklist-io-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linklist-io/linklist-io-2026-12-08T224835.png
security:
- kind: domain-security
  name: TrueStandard Labs Domain Security
  slug: linklist-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: linklist-io
tags:
- Artificial Intelligence
- Data
- Platform
- MCP
- Collection
website: https://linklist.io/
---
