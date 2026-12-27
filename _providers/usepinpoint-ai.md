---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
  score: 6.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pinpoint Agentic Access
  operation_count: 1
  slug: usepinpoint-ai-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Free JSON API for the sales tools and datasets published by Pinpoint.
  name: Pinpoint sales tools API
  slug: pinpoint-sales-tools-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/usepinpoint-ai/agentic-access/usepinpoint-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usepinpoint-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usepinpoint-ai/plans/usepinpoint-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usepinpoint-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usepinpoint-ai/rules/usepinpoint-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/usepinpoint-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/usepinpoint-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usepinpoint-ai/conformance/usepinpoint-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usepinpoint-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usepinpoint-ai/llms/usepinpoint-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usepinpoint-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/usepinpoint-ai/mcp/usepinpoint-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usepinpoint-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usepinpoint-ai/mcp/usepinpoint-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usepinpoint-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/usepinpoint-ai/hosts/usepinpoint-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usepinpoint-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usepinpoint-ai/vendors/usepinpoint-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usepinpoint-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://usepinpoint.ai/resources/workflows/lead-response-in-the-first-five-minutes/
- group: docs
  title: ''
  type: APIReference
  url: https://usepinpoint.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/usepinpoint-ai/security/usepinpoint-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usepinpoint-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usepinpoint.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://usepinpoint.ai/resources/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://usepinpoint.ai/product#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usepinpoint.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usepinpoint.ai/privacy/
created: '2026-11-27'
description: Pinpoint provides AI‑powered conversation intelligence for phone and text sales teams, helping them capture buying signals, coach reps, and improve follow‑up. Founded in 2026 in Miami, the company combines sales expertise with AI technology to deliver real‑time insights from calls and messages. Their platform offers call intelligence, text analysis, email insights, manager assistance, and workflow automation, aiming to boost revenue and efficiency for sales organizations.
image: https://usepinpoint.ai/assets/og/pinpoint-2026-09-25.png
layout: provider
mcp_servers:
- description: Remote MCP server at usepinpoint.ai.
  name: Pinpoint MCP Server
  slug: usepinpoint-ai-mcp-yml
modified: '2026-11-27'
name: Pinpoint
nav: Providers
network: true
overview: 'Pinpoint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Conversation Intelligence, Sales Coaching, Call Review, Text Intelligence, and CRM Integration.


  The Pinpoint catalog on APIs.io includes 1 Spectral governance ruleset.


  Pinpoint''s developer surface includes getting-started guide, API reference, documentation, pricing, and 14 more developer resources.'
plans:
- name: Pinpoint Plans Pricing
  plan_count: 3
  slug: usepinpoint-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Pinpoint API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: usepinpoint-ai-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 26.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pinpoint Domain Security
  slug: usepinpoint-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-tools
  slug: usepinpoint-ai-listTools
  url: https://artifacts.apis.io/usepinpoint-ai/skills/usepinpoint-ai-listTools.md
slug: usepinpoint-ai
tags:
- Conversation Intelligence
- Sales Coaching
- Call Review
- Text Intelligence
- CRM Integration
website: https://usepinpoint.ai/
---
