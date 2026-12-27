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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: khive AI provides cognitive infrastructure for AI agents, offering persistent memory, knowledge graphs, task orchestration, and multi‑agent coordination.
  name: khive AI API
  slug: api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/khive-ai/plans/khive-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/khive-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/khive-ai/changelog/khive-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/khive-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/khive-ai/authentication/khive-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/khive-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/khive-ai/llms/khive-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/khive-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/khive-ai/well-known/khive-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/khive-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/khive-ai/hosts/khive-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/khive-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/khive-ai/vendors/khive-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/khive-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.khive.ai/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ohdearquant
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.khive.ai/changelog
- group: start
  title: ''
  type: Login
  url: https://khive.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.khive.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/khive-ai/security/khive-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khive-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.khive.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.khive.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.khive.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.khive.ai/docs/plans
coverage:
  checked: '2026-11-13'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.khive.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: khive AI provides cognitive infrastructure for AI agents, offering persistent memory, knowledge graphs, task orchestration, and multi‑agent coordination. Built in Rust, it delivers cloud services with tiered pricing (Start $8/mo, Plus $25/mo, Pro $100/mo) to enable developers to integrate advanced memory and reasoning capabilities into their applications.
image: https://www.khive.ai/api/og
layout: provider
modified: '2026-11-13'
name: khive AI
nav: Providers
network: true
overview: 'khive AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cognitive Infrastructure, Memory, Knowledge Graph, and Multi-Agent.


  khive AI''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: khive AI Plans Pricing
  plan_count: 3
  slug: khive-ai-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 26.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.66
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khive-ai/khive-ai-2026-12-08T222719.png
security:
- kind: authentication
  name: khive AI Authentication
  slug: khive-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: khive AI Domain Security
  slug: khive-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: khive-ai
tags:
- Artificial Intelligence
- Cognitive Infrastructure
- Memory
- Knowledge Graph
- Multi-Agent
website: https://www.khive.ai/
---
