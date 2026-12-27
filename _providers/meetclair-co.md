---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
    agent_card: near-conformant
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for retailer agent interactions as described in the developer guide.
  name: MeetClair API
  slug: meetclair-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/meetclair-co/plans/meetclair-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetclair-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/meetclair-co/llms/meetclair-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetclair-co-llms.txt
- group: other
  href: https://artifacts.apis.io/meetclair-co/a2a/meetclair-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meetclair-co-a2a.yml
- group: other
  href: https://artifacts.apis.io/meetclair-co/hosts/meetclair-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meetclair-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetclair-co/vendors/meetclair-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meetclair-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meetclair-co/security/meetclair-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetclair-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meetclair.co/
- group: docs
  title: ''
  type: Documentation
  url: https://meetclair.co/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://meetclair.co/.well-known/ucp
- group: commercial
  title: ''
  type: Pricing
  url: https://meetclair.co/start
coverage:
  checked: '2026-11-18'
  detail: Provider documentation is public HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL, or MCP spec discovered.
  evidence:
  - status: 200
    url: https://meetclair.co/guides/agent-ready-store.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Clair provides retailers with a dedicated front‑door for consumer‑agent interactions, enabling stores to maintain control over offers, carts, and customer relationships while allowing agents to query product information safely. The platform offers a free agent check, a paid plan at $299 per month per store, and a pilot waitlist for larger retailers. By acting as an edge service, Clair helps retailers avoid lost sales caused by CAPTCHAs or agent‑unfriendly pages, ensuring a smoother buying experience for agents and preserving data privacy.
layout: provider
modified: '2026-11-18'
name: Clair
nav: Providers
network: true
overview: 'Clair is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Artificial Intelligence, Agents, and E-Commerce.


  Clair''s developer surface includes documentation, API reference, pricing, and 7 more developer resources.'
plans:
- name: Clair Plans Pricing
  plan_count: 1
  slug: meetclair-co-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance: null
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
screenshot: https://apis.io/screenshots/meetclair-co/meetclair-co-2026-12-08T230625.png
security:
- kind: domain-security
  name: Clair Domain Security
  slug: meetclair-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: meetclair-co
tags:
- Company
- Retail
- Artificial Intelligence
- Agents
- E-Commerce
website: https://meetclair.co/
---
