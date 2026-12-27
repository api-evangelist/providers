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
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/humanproblems-ai/llms/humanproblems-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanproblems-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/humanproblems-ai/a2a/humanproblems-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanproblems-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/humanproblems-ai/well-known/humanproblems-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanproblems-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanproblems-ai/hosts/humanproblems-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanproblems-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanproblems-ai/vendors/humanproblems-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanproblems-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanproblems.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanproblems.ai/privacy
- group: auth
  href: https://artifacts.apis.io/humanproblems-ai/security/humanproblems-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanproblems-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanproblems.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://humanproblems.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-11'
  detail: No public developer portal or machine‑readable API specification is available.
  evidence:
  - status: 200
    url: https://humanproblems.ai/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: 'humanproblems-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-11'
name: humanproblems-ai
nav: Providers
network: true
overview: humanproblems-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents and Human Services.
random_paper: 12
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 33.9
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humanproblems-ai/humanproblems-ai-2026-12-08T215433.png
security:
- kind: domain-security
  name: humanproblems-ai Domain Security
  slug: humanproblems-ai-domain-security
  summary_line: TLSv1.3
slug: humanproblems-ai
tags:
- AI Agents
- Human Services
website: https://humanproblems.ai/
---
