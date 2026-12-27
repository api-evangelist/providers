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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rithmo-ai/plans/rithmo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rithmo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rithmo-ai/llms/rithmo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rithmo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/rithmo-ai/well-known/rithmo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rithmo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rithmo-ai/hosts/rithmo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rithmo-ai-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.rithmo.ai/
- group: auth
  href: https://artifacts.apis.io/rithmo-ai/security/rithmo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rithmo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rithmo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rithmo.ai/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://rithmo.ai/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://rithmo.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rithmo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rithmo.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://rithmo.ai/contact
coverage:
  checked: '2026-11-23'
  detail: The public platform page provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://rithmo.ai/platform
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Rithmo provides an AI agent governance platform that ensures autonomous agents operate safely within enterprise environments. By applying seven layered guard mechanisms, Rithmo prevents rogue actions, data exfiltration, and costly loops, offering audit trails, custom rule enforcement, and secure deployment options on cloud or private instances. Founded in 2025, the company aims to make AI agents trustworthy for real‑world business workloads across sales, support, operations, and more.
layout: provider
modified: '2026-11-23'
name: Rithmo
nav: Providers
network: true
overview: 'Rithmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Governance, Enterprise, Automation, and Safety.


  Rithmo''s developer surface includes documentation, getting-started guide, pricing, support, and 9 more developer resources.'
plans:
- name: Rithmo Plans Pricing
  plan_count: 3
  slug: rithmo-ai-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rithmo Domain Security
  slug: rithmo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rithmo-ai
tags:
- Artificial Intelligence
- Governance
- Enterprise
- Automation
- Safety
website: https://rithmo.ai/
---
