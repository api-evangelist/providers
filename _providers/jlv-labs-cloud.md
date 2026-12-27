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
- description: Agent-to-Agent (A2A) protocol endpoint for FREIA, JLV Labs' France real-estate intelligence agent. Declared skills cover document analysis, DVF market analysis, cadastre, urbanism, regulation and deci
  name: FREIA A2A Agent
  slug: freia-a2a-agent
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/jlv-labs-cloud/hosts/jlv-labs-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jlv-labs-cloud-hosts.yml
- group: commercial
  href: https://artifacts.apis.io/jlv-labs-cloud/plans/jlv-labs-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jlv-labs-cloud-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/jlv-labs-cloud/security/jlv-labs-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jlv-labs-cloud-domain-security.yml
created: '2026-12-23'
description: JLV Labs operates FREIA (France Real Estate Intelligence Agent), an A2A protocol agent that produces structured French property and territory analysis from supported public-data sources (DVF transactions, cadastre, PLU/PLUi urbanism, Legifrance and Service-Public snapshots) with deterministic reporting. Public commercial SendMessage requests are priced per mission and paid with x402 v2 in USDC on Base; private A2A and task-management operations are Bearer-protected. The agent is listed in the A2A Registry; its apex domain jlv-labs.cloud is a parked Hostinger page and the agent host freia.jlv-labs.cloud did not serve its card during the 2026-12-23 pass.
layout: provider
modified: '2026-12-23'
name: JLV Labs
nav: Providers
network: true
overview: JLV Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, AI Agents, Real Estate, and France.
plans:
- name: JLV Labs Plans Pricing
  plan_count: 1
  slug: jlv-labs-cloud-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 9.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JLV Labs Domain Security
  slug: jlv-labs-cloud-domain-security
  summary_line: TLSv1.3
slug: jlv-labs-cloud
tags:
- Company
- A2A
- AI Agents
- Real Estate
- France
- Property Data
- x402
- Payments
---
