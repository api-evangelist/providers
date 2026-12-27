---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Regzy API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Regzy API
  slug: reg-bot-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/reg-bot-ai/plans/reg-bot-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reg-bot-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reg-bot-ai/rules/reg-bot-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/reg-bot-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/reg-bot-ai/json-ld/reg-bot-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reg-bot-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/reg-bot-ai/vocabulary/reg-bot-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reg-bot-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reg-bot-ai/data-model/reg-bot-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reg-bot-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reg-bot-ai/changelog/reg-bot-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reg-bot-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/reg-bot-ai/conformance/reg-bot-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reg-bot-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reg-bot-ai/llms/reg-bot-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reg-bot-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/reg-bot-ai/mcp/reg-bot-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reg-bot-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/reg-bot-ai/hosts/reg-bot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reg-bot-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reg-bot-ai/vendors/reg-bot-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reg-bot-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reg-bot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reg-bot.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reg-bot.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.reg-bot.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.reg-bot.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.reg-bot.ai/blog
- group: auth
  href: https://artifacts.apis.io/reg-bot-ai/security/reg-bot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reg-bot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reg-bot.ai/
coverage:
  checked: '2026-11-23'
  detail: The provider’s site redirects to a 404 for /openapi.json, offering no machine‑readable contract.
  evidence:
  - status: 404
    url: https://reg-bot.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Regzy provides AI‑powered compliance, security and integrity tools for small businesses. Their mission is to simplify navigating local regulations, offering hyper‑local guidance, dispute‑guard for Stripe, email security, and other compliance solutions. Regzy builds tools that let owners review work before submission, ensuring accuracy and control while avoiding overpromising outcomes.
image: https://www.regzy.app/og/regzy-home-v3.jpg?v=20261027
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: reg-bot-ai-post-api-mcp-request
jsonld:
- class_count: 1
  name: Reg Bot Ai Context
  property_count: 4
  slug: reg-bot-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.reg-bot.ai.
  name: Regzy MCP Server
  slug: reg-bot-ai-mcp-yml
modified: '2026-11-22'
name: Regzy
nav: Providers
network: true
overview: 'Regzy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Artificial Intelligence, Small Business, Security, and Integrity.


  The Regzy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regzy''s developer surface includes changelog, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Regzy Plans Pricing
  plan_count: 2
  slug: reg-bot-ai-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Regzy API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: reg-bot-ai-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 26.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 26.5
  provenance:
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Regzy Domain Security
  slug: reg-bot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reg-bot-ai
tags:
- Compliance
- Artificial Intelligence
- Small Business
- Security
- Integrity
website: https://reg-bot.ai/
---
