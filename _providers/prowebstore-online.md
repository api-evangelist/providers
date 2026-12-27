---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at the developer portal, but no machine‑readable contract was found.
  name: ProWebStore API
  slug: prowebstore-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/prowebstore-online/plans/prowebstore-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prowebstore-online-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/prowebstore-online/llms/prowebstore-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prowebstore-online-llms.txt
- group: other
  href: https://artifacts.apis.io/prowebstore-online/hosts/prowebstore-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prowebstore-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/prowebstore-online/vendors/prowebstore-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prowebstore-online-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.prowebstore.online/admin/login
- group: company
  title: ''
  type: Blog
  url: https://prowebstore.online/templates/blog
- group: auth
  href: https://artifacts.apis.io/prowebstore-online/security/prowebstore-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prowebstore-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prowebstore.online/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prowebstore.online/guide/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://prowebstore.online/pricing
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the API or docs hosts.
  evidence:
  - status: 404
    url: https://api.prowebstore.online/openapi.json
  - status: 404
    url: https://docs.prowebstore.online/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: ProWebStore is an AI‑operated knowledge‑graph content management system designed for serious business websites. It lets users create and manage structured content, themes, pages, and storefronts through conversational AI rather than traditional admin panels. Built on Cloudflare’s edge, the platform renders instantly worldwide and offers templates, pricing plans, and a developer console for site owners.
image: https://prowebstore.online/og-image.png?v=2026-11-18
layout: provider
modified: '2026-11-22'
name: ProWebStore
nav: Providers
network: true
overview: 'ProWebStore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, CMS, Knowledge Graph, Content Management, and Business.


  ProWebStore''s developer surface includes engineering blog, documentation, pricing, and 7 more developer resources.'
plans:
- name: ProWebStore Plans Pricing
  plan_count: 1
  slug: prowebstore-online-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 15.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProWebStore Domain Security
  slug: prowebstore-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prowebstore-online
tags:
- Artificial Intelligence
- CMS
- Knowledge Graph
- Content Management
- Business
website: https://prowebstore.online/
---
