---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 652
  human_in_the_loop: 21
  name: APIClaw Agentic Access
  operation_count: 1149
  slug: apiclaw-agentic-access
  summary_line: 1149 operations · 652 acting · 21 human-in-the-loop
api_count: 1
apis:
- baseURL: https://apiclaw.biz/v1/
  baseurl_source: declared
  description: APIClaw provides a unified API to access multiple large language models via an OpenAI‑compatible interface. See the Quick start documentation for usage.
  name: APIClaw
  slug: apiclaw
artifact_total: 14
asyncapis:
- description: ''
  name: Apiclaw Webhooks
  slug: apiclaw-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://apiclaw.biz/#pricing
- group: other
  href: https://artifacts.apis.io/apiclaw/capabilities/apiclaw-capability-edges.yml
  title: APIClaw Business Capability Map
  type: CapabilityMap
  url: capabilities/apiclaw-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://apiclaw.biz/claude-code-api-setup/
- group: agent
  href: https://artifacts.apis.io/apiclaw/agentic-access/apiclaw-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiclaw-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/apiclaw/plans/apiclaw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiclaw-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apiclaw/rules/apiclaw-rules.yml
  title: ''
  type: Spectral
  url: rules/apiclaw-rules.yml
- group: design
  href: https://artifacts.apis.io/apiclaw/json-ld/apiclaw-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiclaw-context.jsonld
- group: design
  href: https://artifacts.apis.io/apiclaw/vocabulary/apiclaw-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiclaw-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apiclaw/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apiclaw/asyncapi/apiclaw-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apiclaw-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apiclaw/data-model/apiclaw-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiclaw-data-model.yml
- group: auth
  href: https://artifacts.apis.io/apiclaw/authentication/apiclaw-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiclaw-authentication.yml
- group: design
  href: https://artifacts.apis.io/apiclaw/errors/apiclaw-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiclaw-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiclaw/conformance/apiclaw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiclaw-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiclaw/llms/apiclaw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiclaw-llms.txt
- group: agent
  href: https://artifacts.apis.io/apiclaw/mcp/apiclaw-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiclaw-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apiclaw/well-known/apiclaw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiclaw-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiclaw/hosts/apiclaw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiclaw-hosts.yml
- group: auth
  href: https://artifacts.apis.io/apiclaw/security/apiclaw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiclaw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiclaw.biz/
- group: docs
  title: ''
  type: Documentation
  url: https://apiclaw.biz/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://apiclaw.biz/docs/
- group: company
  title: ''
  type: Blog
  url: https://apiclaw.biz/blog/
- group: operate
  title: ''
  type: Support
  url: https://apiclaw.biz/ui/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apiclaw.biz/docs/
- group: start
  title: ''
  type: SignUp
  url: https://apiclaw.biz/ui/signup/
created: '2026-09-27'
description: APIClaw provides a unified API access to multiple large language models including Claude, GPT, Gemini, and DeepSeek. Users can obtain an OpenAI‑compatible key for a flat‑rate subscription starting at $19 per month, with no per‑token billing or usage caps. The platform offers a developer portal, comprehensive documentation, pricing plans, and a blog, targeting AI developers and businesses seeking cost‑effective multi‑model access.
finops:
- has_sources: true
  method: derived
  name: APIClaw Finops
  primary_unit: subscription
  service_category: ''
  slug: apiclaw-finops
  template: false
image: https://apiclaw.biz/favicon.ico
jsonld:
- class_count: 120
  name: Apiclaw Context
  property_count: 333
  slug: apiclaw-context
layout: provider
mcp_servers:
- description: Remote MCP server at apiclaw.biz.
  name: APIClaw MCP Server
  slug: apiclaw-mcp-yml
modified: '2026-09-27'
name: APIClaw
nav: Providers
network: true
overview: 'APIClaw publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: APIClaw. Tagged areas include Company, Artificial Intelligence, LLM, Software-as-a-Service, and Platform.


  The APIClaw catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  APIClaw''s developer surface includes pricing, getting-started guide, authentication, documentation, API reference, engineering blog, support, and 19 more developer resources.'
plans:
- name: APIClaw Plans Pricing
  plan_count: 7
  slug: apiclaw-plans-pricing
- name: APIClaw Price Estimates
  plan_count: 0
  slug: apiclaw-price-estimates
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: APIClaw API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 5
  slug: apiclaw-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 46.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.09
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 151
    mcp: first-party
    skills: derived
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
    score: 33.3
screenshot: https://apis.io/screenshots/apiclaw/apiclaw-2026-10-11T095928.png
security:
- kind: authentication
  name: APIClaw Authentication
  slug: apiclaw-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: APIClaw Domain Security
  slug: apiclaw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: apiclaw-billing-purchase-plan
  slug: apiclaw-billing-purchase-plan
  url: https://artifacts.apis.io/apiclaw/skills/apiclaw-billing-purchase-plan.md
- name: apiclaw-create-and-retrieve-response
  slug: apiclaw-create-and-retrieve-response
  url: https://artifacts.apis.io/apiclaw/skills/apiclaw-create-and-retrieve-response.md
- name: apiclaw-customer-management
  slug: apiclaw-customer-management
  url: https://artifacts.apis.io/apiclaw/skills/apiclaw-customer-management.md
slug: apiclaw
tags:
- Company
- Artificial Intelligence
- LLM
- Software-as-a-Service
- Platform
website: https://apiclaw.biz/
---
