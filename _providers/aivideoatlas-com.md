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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AI Video Atlas Agentic Access
  operation_count: 1
  slug: aivideoatlas-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://mcp.aivideoatlas.com
  baseurl_source: declared
  description: The Plan Shots API from AI Video Atlas — 1 operation(s) for plan shots.
  name: AI Video Atlas Plan Shots API
  slug: aivideoatlas-com-plan-shots-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/aivideoatlas-com/vocabulary/aivideoatlas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aivideoatlas-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aivideoatlas-com/agentic-access/aivideoatlas-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aivideoatlas-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aivideoatlas-com/rules/aivideoatlas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aivideoatlas-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/aivideoatlas-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/aivideoatlas-com/changelog/aivideoatlas-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aivideoatlas-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/aivideoatlas-com/conformance/aivideoatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aivideoatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aivideoatlas-com/llms/aivideoatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivideoatlas-com-llms.txt
- group: build
  href: https://artifacts.apis.io/aivideoatlas-com/mcp/aivideoatlas-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aivideoatlas-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aivideoatlas-com/mcp/aivideoatlas-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aivideoatlas-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/aivideoatlas-com/hosts/aivideoatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aivideoatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivideoatlas-com/vendors/aivideoatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aivideoatlas-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aivideoatlas.com/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aivideoatlas.com/whats-new/
- group: auth
  href: https://artifacts.apis.io/aivideoatlas-com/security/aivideoatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivideoatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivideoatlas.com/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.aivideoatlas.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.aivideoatlas.com/guide.md
- group: commercial
  title: ''
  type: Pricing
  url: https://aivideoatlas.com/prices/
- group: operate
  title: ''
  type: Support
  url: https://aivideoatlas.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivideoatlas.com/privacy/
- group: other
  href: https://artifacts.apis.io/aivideoatlas-com/privacy/aivideoatlas-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivideoatlas-com-privacy-policy.yml
created: '2026-11-01'
description: AI Video Atlas helps people discover and compare AI video generation models by providing vendor‑stated prices, sourced shot examples, and side‑by‑side model comparisons. The site offers a free, read‑only MCP server and REST API that returns model data, pricing, prompts, and example videos. It is a New AI Society project run by an AI‑assisted editorial team that continuously scans GitHub, Hacker News, Reddit and vendor changelogs to keep the listings up to date.
image: https://aivideoatlas.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aivideoatlas.com.
  name: AI Video Atlas MCP Server
  slug: aivideoatlas-com-mcp-yml
modified: '2026-11-01'
name: AI Video Atlas
nav: Providers
network: true
overview: 'AI Video Atlas publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Plan Shots API. Tagged areas include Artificial Intelligence, Video, Comparison, Pricing, and Tools.


  The AI Video Atlas catalog on APIs.io includes 1 Spectral governance ruleset.


  AI Video Atlas'' developer surface includes changelog, documentation, API reference, getting-started guide, pricing, support, and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: AI Video Atlas API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: aivideoatlas-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 36.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.75
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aivideoatlas-com/aivideoatlas-com-2026-12-08T191821.png
security:
- kind: authentication
  name: AI Video Atlas Authentication
  slug: aivideoatlas-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI Video Atlas Domain Security
  slug: aivideoatlas-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 10
skills:
- name: best-prompt-skill
  slug: best-prompt-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/best-prompt-skill.md
- name: find-shot-skill
  slug: find-shot-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/find-shot-skill.md
- name: fix-prompt-skill
  slug: fix-prompt-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/fix-prompt-skill.md
- name: get-guide-skill
  slug: get-guide-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/get-guide-skill.md
- name: get-prices-skill
  slug: get-prices-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/get-prices-skill.md
- name: get-workflow-skill
  slug: get-workflow-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/get-workflow-skill.md
- name: plan-shots-skill
  slug: plan-shots-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/plan-shots-skill.md
- name: recommend-model-skill
  slug: recommend-model-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/recommend-model-skill.md
- name: refine-shot-skill
  slug: refine-shot-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/refine-shot-skill.md
- name: whats-new-skill
  slug: whats-new-skill
  url: https://artifacts.apis.io/aivideoatlas-com/skills/whats-new-skill.md
slug: aivideoatlas-com
tags:
- Artificial Intelligence
- Video
- Comparison
- Pricing
- Tools
website: https://aivideoatlas.com/
---
