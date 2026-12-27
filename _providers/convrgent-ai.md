---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://convrgent.ai
  baseurl_source: declared
  description: Convrgent API — KYH (Know Your Human) + BLAH (Be Like A Human) + KYB (Know Your Buyer)
  name: Convrgent API
  slug: convrgent-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/convrgent-ai/rules/convrgent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/convrgent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/convrgent-ai/conformance/convrgent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convrgent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convrgent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convrgent-ai/errors/convrgent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convrgent-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/convrgent-ai/llms/convrgent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convrgent-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/convrgent-ai/a2a/convrgent-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/convrgent-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/convrgent-ai/mcp/convrgent-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/convrgent-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/convrgent-ai/mcp/convrgent-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convrgent-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/convrgent-ai/hosts/convrgent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convrgent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/convrgent-ai/vendors/convrgent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convrgent-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convrgent-ai/security/convrgent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convrgent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convrgent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://convrgent.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://convrgent.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Convrgent
created: '2026-10-30'
description: Convrgent is a personality intelligence platform for AI agents, offering 45 API endpoints across 11 personality frameworks such as Socionics, Enneagram, Human Design, BaZi, Vedic astrology, Numerology, and OCEAN. It operates on a pay‑per‑call model using the x402 protocol in USDC, requiring no API keys or signup. The service enables agents to profile humans, emulate human communication, and gain buyer intelligence, all without traditional authentication barriers.
image: https://convrgent.ai/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at convrgent.ai.
  name: convrgent-ai MCP Server
  slug: convrgent-ai-mcp-yml
modified: '2026-10-30'
name: convrgent-ai
nav: Providers
network: true
overview: 'convrgent-ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Convrgent API. Tagged areas include Artificial Intelligence, Personality-Intelligence, x402, and Microservices.


  The convrgent-ai catalog on APIs.io includes 1 Spectral governance ruleset.


  convrgent-ai''s developer surface includes documentation, API reference, and 13 more developer resources.'
plans:
- name: convrgent-ai Plans Pricing
  plan_count: 0
  slug: convrgent-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: convrgent-ai Rate Limits
  slug: convrgent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: convrgent-ai API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: convrgent-ai-rules
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 15.9
    contract_quality: 28.6
    developer_ergonomics: 18.0
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/convrgent-ai/convrgent-ai-2026-11-03T125243.png
security:
- kind: authentication
  name: convrgent-ai Authentication
  slug: convrgent-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: convrgent-ai Domain Security
  slug: convrgent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: blah
  slug: convrgent-ai-blah-skill
  url: https://artifacts.apis.io/convrgent-ai/skills/convrgent-ai-blah-skill.md
- name: kyb
  slug: convrgent-ai-kyb-skill
  url: https://artifacts.apis.io/convrgent-ai/skills/convrgent-ai-kyb-skill.md
- name: kyh
  slug: convrgent-ai-kyh-skill
  url: https://artifacts.apis.io/convrgent-ai/skills/convrgent-ai-kyh-skill.md
- name: vault
  slug: convrgent-ai-vault-skill
  url: https://artifacts.apis.io/convrgent-ai/skills/convrgent-ai-vault-skill.md
slug: convrgent-ai
tags:
- Artificial Intelligence
- Personality-Intelligence
- x402
- Microservices
website: https://convrgent.ai/
---
