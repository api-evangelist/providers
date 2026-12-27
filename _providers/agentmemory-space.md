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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/agentmemory-space/plans/agentmemory-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentmemory-space-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/agentmemory-space/llms/agentmemory-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentmemory-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentmemory-space/well-known/agentmemory-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentmemory-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentmemory-space/hosts/agentmemory-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentmemory-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentmemory-space/vendors/agentmemory-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentmemory-space-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentmemory.space/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentmemory.space/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentmemory.space/pricing/
- group: auth
  href: https://artifacts.apis.io/agentmemory-space/security/agentmemory-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentmemory-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentmemory.space/
- group: commercial
  href: https://artifacts.apis.io/agentmemory-space/terms/agentmemory-space-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentmemory-space-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentmemory-space/privacy/agentmemory-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentmemory-space-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentmemory-space/eligibility/agentmemory-space-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentmemory-space-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentmemory-space/ai-preferences/agentmemory-space-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentmemory-space-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentmemory-space/data-license/agentmemory-space-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentmemory-space-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: no-response
    url: https://api.agentmemory.space/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Agentmemory provides a persistent memory layer for AI coding agents, enabling teams to capture, retrieve, and govern agent session data across workflows. The platform supports Claude Code, Codex, Cursor, and OpenAI agents, offering features like hybrid recall, review before share, and memory actions. It includes a marketplace for memory packs, pricing plans for teams, and integrates with MCP tools to ensure secure, governed memory for AI-driven development.
image: https://agentmemory.space/assets/agentmemory-workspace.svg
layout: provider
modified: '2026-11-01'
name: Agentmemory
nav: Providers
network: true
overview: 'Agentmemory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Platform, Team, and Agents.


  Agentmemory''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Agentmemory Plans Pricing
  plan_count: 3
  slug: agentmemory-space-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/agentmemory-space/agentmemory-space-2026-12-08T091738.png
security:
- kind: domain-security
  name: Agentmemory Domain Security
  slug: agentmemory-space-domain-security
  summary_line: TLSv1.3
slug: agentmemory-space
tags:
- Artificial Intelligence
- Memory
- Platform
- Team
- Agents
website: https://agentmemory.space/
---
