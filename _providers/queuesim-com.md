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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/queuesim-com/plans/queuesim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/queuesim-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/queuesim-com/llms/queuesim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/queuesim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/queuesim-com/hosts/queuesim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/queuesim-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://queuesim.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://queuesim.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.queuesim.com/pricing
- group: auth
  href: https://artifacts.apis.io/queuesim-com/security/queuesim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/queuesim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://queuesim.com/
- group: agent
  title: ''
  type: mcp
  url: https://queuesim.com/mcp
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found; only an MCP JSON document is available.
  evidence:
  - status: 200
    url: https://queuesim.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QueueSim provides a free, web‑based queueing simulator that helps businesses and operations staff estimate staffing needs and wait times. Users can input arrival rates, service times, and shift schedules for various models such as coffee shops, call centers, or custom scenarios. The tool runs discrete‑event simulations in real‑time, offering metrics like average wait, queue length, and utilization without requiring sign‑up or an API key. It is built by ChiAha™ and integrates with AI assistants like Claude for on‑demand staffing queries.
image: https://queuesim.com/images/og-image.png
layout: provider
modified: '2026-11-22'
name: QueueSim
nav: Providers
network: true
overview: 'QueueSim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Queueing, Simulation, Staffing, and AI Integration.


  QueueSim''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: QueueSim Plans Pricing
  plan_count: 4
  slug: queuesim-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QueueSim Domain Security
  slug: queuesim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: queuesim-com
tags:
- Queueing
- Simulation
- Staffing
- AI Integration
website: https://queuesim.com/
---
