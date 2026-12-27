---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: Penholder provides a governed backend platform for AI agents with spreadsheet-like governance and database connectors.
  name: Penholder API
  slug: penholder-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/penholder-ai/plans/penholder-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/penholder-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/penholder-ai/llms/penholder-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penholder-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/penholder-ai/hosts/penholder-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penholder-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://penholder.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://penholder.ai/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://penholder.ai/pricing.html
- group: auth
  href: https://artifacts.apis.io/penholder-ai/security/penholder-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penholder-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://penholder.ai/
coverage:
  checked: '2026-11-20'
  detail: API endpoints require bearer token authentication, returning 401 Unauthorized.
  evidence:
  - status: 401
    url: https://api.penholder.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-20'
description: Penholder provides a governed backend platform for AI agents, ensuring that every agent-generated write is held for human approval before being committed. The system offers spreadsheet-like governance, database connectors, and fine-grained audit logs, helping organizations prevent unauthorized data changes while leveraging AI productivity. It supports multiple databases, integrates with popular AI frameworks, and complies with security standards such as OWASP LLM06 and EU AI Act requirements.
layout: provider
modified: '2026-11-20'
name: Penholder
nav: Providers
network: true
overview: 'Penholder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Governance, Agents, Security, and Database.


  Penholder''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: Penholder Plans Pricing
  plan_count: 5
  slug: penholder-ai-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Penholder Domain Security
  slug: penholder-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: penholder-ai
tags:
- Artificial Intelligence
- Governance
- Agents
- Security
- Database
website: https://penholder.ai/
---
