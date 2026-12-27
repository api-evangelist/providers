---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SkillsSafe Agentic Access
  operation_count: 4
  slug: skillssafe-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 3
apis:
- description: Platform metadata
  name: SkillsSafe Meta API
  slug: skillssafe-com-meta-api
- description: Scan report retrieval
  name: SkillsSafe Reports API
  slug: skillssafe-com-reports-api
- description: Skill security scanning endpoints
  name: SkillsSafe Scanning API
  slug: skillssafe-com-scanning-api
artifact_total: 14
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://skillssafe.com/api/mcp
- group: agent
  href: https://artifacts.apis.io/skillssafe-com/agentic-access/skillssafe-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillssafe-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skillssafe-com/rate-limits/skillssafe-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skillssafe-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skillssafe-com/plans/skillssafe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillssafe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/rules/skillssafe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/skillssafe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/json-ld/skillssafe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skillssafe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/skillssafe-com/vocabulary/skillssafe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skillssafe-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skillssafe-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/data-model/skillssafe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skillssafe-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/conventions/skillssafe-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillssafe-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillssafe-com/authentication/skillssafe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillssafe-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/lifecycle/skillssafe-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillssafe-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/errors/skillssafe-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillssafe-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillssafe-com/conformance/skillssafe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillssafe-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillssafe-com/overlays/skillssafe-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillssafe-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillssafe-com/llms/skillssafe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillssafe-com-llms.txt
- group: build
  href: https://artifacts.apis.io/skillssafe-com/mcp/skillssafe-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillssafe-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/skillssafe-com/hosts/skillssafe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillssafe-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillssafe-com/integrations/skillssafe-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillssafe-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillssafe-com/vendors/skillssafe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillssafe-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skillssafe-com/security/skillssafe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillssafe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillssafe.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://skillssafe.com/en/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://skillssafe.com/en/integrate
- group: operate
  title: ''
  type: Support
  url: https://skillssafe.com/en/feedback
created: '2026-11-30'
description: SkillsSafe (SkillsSafe.com) is a free security scanner for AI agent skills. It scans SKILL.md files, MCP configurations and system prompts before installation for credential theft, data exfiltration, prompt injection, shell injection and reverse shells, hidden zero-width Unicode characters, malware indicators, memory poisoning and scope creep. It supports OpenClaw, Claude Code, Cursor, Codex and other MCP-compatible agents, and is offered as a web scanner, a REST API and a remote MCP server, with no signup or API key required.
image: https://skillssafe.com/icon.svg
json_schemas:
- name: FullReport
  property_count: 14
  slug: skillssafe-com-full-report
- name: ScanResult
  property_count: 12
  slug: skillssafe-com-scan-result
jsonld:
- class_count: 1
  name: Skillssafe Com Context
  property_count: 12
  slug: skillssafe-com-context
layout: provider
mcp_servers:
- description: ''
  name: SkillsSafe MCP Server
  slug: mcp
modified: '2026-11-30'
name: SkillsSafe
nav: Providers
network: true
overview: 'SkillsSafe is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Meta API, Reports API, and Scanning API. Tagged areas include Company, AI Agents, Security, Agent Skills, and MCP.


  The SkillsSafe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SkillsSafe''s developer surface includes authentication, API reference, getting-started guide, support, and 21 more developer resources.'
plans:
- name: SkillsSafe Plans Pricing
  plan_count: 1
  slug: skillssafe-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: SkillsSafe Rate Limits
  slug: skillssafe-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SkillsSafe API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: skillssafe-com-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 40.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 45.9
    discoverability: 80.0
    operational_transparency: 28.6
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkillsSafe Authentication
  slug: skillssafe-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SkillsSafe Domain Security
  slug: skillssafe-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: scan-skill-before-install
  slug: skillssafe-com-scan-skill-before-install
  url: https://artifacts.apis.io/skillssafe-com/skills/skillssafe-com-scan-skill-before-install.md
slug: skillssafe-com
tags:
- Company
- AI Agents
- Security
- Agent Skills
- MCP
- Prompt Injection
- Scanning
website: https://skillssafe.com/en
---
