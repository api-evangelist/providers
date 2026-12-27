---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/openmark-ai/plans/openmark-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openmark-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openmark-ai/changelog/openmark-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openmark-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/openmark-ai/conformance/openmark-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openmark-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openmark-ai/llms/openmark-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openmark-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/openmark-ai/mcp/openmark-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openmark-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/openmark-ai/hosts/openmark-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openmark-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/openmark-ai/vendors/openmark-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openmark-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openmark.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openmark.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://openmark.ai/changelog
- group: auth
  href: https://artifacts.apis.io/openmark-ai/security/openmark-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmark-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openmark.ai/
coverage:
  checked: '2026-11-20'
  detail: MCP endpoint https://openmark.ai/mcp returns 405 and only allows POST, blocking GET access.
  evidence:
  - status: 405
    url: https://openmark.ai/mcp
  reason: auth-required
  state: gated
created: '2026-11-19'
description: OpenMark AI provides a platform to benchmark over 100 AI models on user-defined tasks with real API calls, comparing accuracy, cost, speed, and stability to help users find the cheapest model that works for their needs. The service is free to start and does not require API keys, offering an accessible way to evaluate AI performance across a wide range of models.
image: https://openmark.ai/assets/og-image.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at openmark.ai.
  name: OpenMark AI MCP Server
  slug: openmark-ai-mcp-yml
modified: '2026-11-19'
name: OpenMark AI
nav: Providers
network: true
overview: 'OpenMark AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Benchmarking, Machine Learning, Platform, and Open Source.


  OpenMark AI''s developer surface includes changelog and 11 more developer resources.'
plans:
- name: OpenMark AI Plans Pricing
  plan_count: 2
  slug: openmark-ai-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenMark AI Domain Security
  slug: openmark-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openmark-ai
tags:
- Artificial Intelligence
- Benchmarking
- Machine Learning
- Platform
- Open Source
website: https://openmark.ai/
---
