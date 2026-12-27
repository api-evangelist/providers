---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Graph memory service API documented at https://motecloud.io/docs
  name: MoteCloud API
  slug: motecloud-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/motecloud-io/plans/motecloud-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motecloud-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/motecloud-io/authentication/motecloud-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motecloud-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/motecloud-io/llms/motecloud-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motecloud-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/motecloud-io/well-known/motecloud-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motecloud-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/motecloud-io/hosts/motecloud-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motecloud-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/motecloud-io/vendors/motecloud-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motecloud-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://motecloud.io/pricing
- group: start
  title: ''
  type: Login
  url: https://motecloud.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://motecloud.io/docs
- group: company
  title: ''
  type: Blog
  url: https://motecloud.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://motecloud.io/agents
- group: auth
  href: https://artifacts.apis.io/motecloud-io/security/motecloud-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motecloud-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motecloud.io/
coverage:
  checked: '2026-11-18'
  detail: Documentation at https://motecloud.io/docs provides HTML pages but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://motecloud.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MoteCloud provides a production‑grade graph memory service for AI agents, offering durable, auditable context with tenant isolation, hybrid retrieval, replayable event history, and built‑in billing. It targets platform teams needing persistent memory infrastructure without building custom stores, delivering a managed service that integrates embeddings, traversal, and agent‑native billing.
layout: provider
modified: '2026-11-18'
name: MoteCloud
nav: Providers
network: true
overview: 'MoteCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Graph Memory, Production, Platform, and Mote Cloud.


  MoteCloud''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: MoteCloud Plans Pricing
  plan_count: 1
  slug: motecloud-io-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MoteCloud Authentication
  slug: motecloud-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MoteCloud Domain Security
  slug: motecloud-io-domain-security
  summary_line: TLSv1.3
slug: motecloud-io
tags:
- Artificial Intelligence
- Graph Memory
- Production
- Platform
- Mote Cloud
website: https://motecloud.io/
---
