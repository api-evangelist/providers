---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: metabind-ai Agentic Access
  operation_count: 3
  slug: metabind-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Metabind provides an interactive UI platform for AI agents with components, tools, and SDKs. See the documentation for API details.
  name: Metabind API
  slug: metabind-api
artifact_total: 12
asyncapis:
- description: ''
  name: Metabind Ai Webhooks
  slug: metabind-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/metabind-ai/plans/metabind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metabind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/rules/metabind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/metabind-ai-rules.yml
- group: auth
  href: https://artifacts.apis.io/metabind-ai/authentication/metabind-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metabind-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/errors/metabind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metabind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/conformance/metabind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metabind-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metabind-ai/llms/metabind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metabind-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/metabind-ai/a2a/metabind-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/metabind-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/metabind-ai/well-known/metabind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metabind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/metabind-ai/hosts/metabind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metabind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/metabind-ai/vendors/metabind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metabind-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.metabind.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/metabind-ai/security/metabind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metabind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metabind.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.metabind.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.metabind.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.metabind.ai/guides/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metabind.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.metabind.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metabindai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.metabind.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.metabind.ai/.well-known/skills/index.json
coverage:
  checked: '2026-10-30'
  detail: OpenAPI spec at https://docs.metabind.ai/bindjs/openapi.json describes a Plant Store unrelated to Metabind, so no valid contract belongs to this provider.
  evidence:
  - status: 200
    url: https://docs.metabind.ai/bindjs/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Metabind AI provides an interactive UI platform for AI agents, enabling them to respond with charts, tables, comparisons, and forms instead of plain text. The service offers a component kit with ready-made visual elements, customizable themes, and integration with major AI assistants like Claude and ChatGPT. Users can embed their branding, schedule demos, and access a free no‑account demo. Metabind aims to enhance agent answers with rich UI components across various applications.
finops:
- has_sources: true
  method: derived
  name: metabind-ai Finops
  primary_unit: ''
  service_category: ''
  slug: metabind-ai-finops
  template: true
image: https://www.metabind.ai/og/home.png
json_schemas:
- name: NewPlant
  property_count: 3
  slug: metabind-ai-new-plant
- name: Plant
  property_count: 2
  slug: metabind-ai-plant
jsonld:
- class_count: 2
  name: Metabind Ai Context
  property_count: 4
  slug: metabind-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.metabind.ai.
  name: metabind-ai MCP Server
  slug: metabind-ai-hosted-mcp-yml
modified: '2026-10-30'
name: metabind-ai
nav: Providers
network: true
overview: 'metabind-ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Metabind API. Tagged areas include Artificial Intelligence, Platform, UI, Agents, and Interactive.


  The metabind-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  metabind-ai''s developer surface includes authentication, API reference, documentation, getting-started guide, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: metabind-ai Plans Pricing
  plan_count: 4
  slug: metabind-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: metabind-ai API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: metabind-ai-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.01
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 22.5
    developer_ergonomics: 66.7
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metabind-ai/metabind-ai-2026-11-03T135555.png
security:
- kind: authentication
  name: metabind-ai Authentication
  slug: metabind-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: metabind-ai Domain Security
  slug: metabind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metabind-ai
tags:
- Artificial Intelligence
- Platform
- UI
- Agents
- Interactive
- Component Kit
website: https://metabind.ai/
---
