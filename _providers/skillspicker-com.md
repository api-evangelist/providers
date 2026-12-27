---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: quarter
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SkillsPicker Agentic Access
  operation_count: 1
  slug: skillspicker-com-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- description: Streamable HTTP MCP server, no auth, documented in llms.txt with tools recommend_skills, search_skills and list_skill_tags.
  name: SkillsPicker MCP Server
  slug: skillspicker-mcp-server
- description: The Recommend API from SkillsPicker, for recommend.
  name: SkillsPicker Recommend API
  slug: skillspicker-com-recommend-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/skillspicker-com/agentic-access/skillspicker-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillspicker-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skillspicker-com/plans/skillspicker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillspicker-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillspicker-com/rules/skillspicker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/skillspicker-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/skillspicker-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/skillspicker-com/cli/skillspicker-com-cli.yml
  title: ''
  type: CLI
  url: cli/skillspicker-com-cli.yml
- group: design
  href: https://artifacts.apis.io/skillspicker-com/conventions/skillspicker-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillspicker-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillspicker-com/authentication/skillspicker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillspicker-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skillspicker-com/lifecycle/skillspicker-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillspicker-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillspicker-com/errors/skillspicker-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillspicker-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillspicker-com/conformance/skillspicker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillspicker-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillspicker-com/overlays/skillspicker-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillspicker-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillspicker-com/llms/skillspicker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillspicker-com-llms.txt
- group: build
  href: https://artifacts.apis.io/skillspicker-com/mcp/skillspicker-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillspicker-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillspicker-com/well-known/skillspicker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillspicker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillspicker-com/hosts/skillspicker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillspicker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skillspicker-com/vendors/skillspicker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillspicker-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillspicker-com/packages/skillspicker-com-packages.yml
  title: ''
  type: SDKs
  url: packages/skillspicker-com-packages.yml
- group: build
  href: https://artifacts.apis.io/skillspicker-com/packages/skillspicker-com-packages.yml
  title: ''
  type: Packages
  url: packages/skillspicker-com-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://skillspicker.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/skillspicker-com/security/skillspicker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillspicker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillspicker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://skillspicker.com/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://skillspicker.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://skillspicker.com/contact/
- group: company
  title: ''
  type: About
  url: https://skillspicker.com/about/
- group: build
  title: ''
  type: CLI
  url: https://skillspicker.com/cli/
- group: agent
  title: ''
  type: MCPServer
  url: https://skillspicker.com/mcp-server/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillspicker.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillspicker.com/privacy/
- group: other
  title: ''
  type: RefundPolicy
  url: https://skillspicker.com/refunds/
created: '2026-11-30'
description: SkillsPicker, a tool from Fieldnote Labs (Missouri, USA), matches a GitHub repo or project stack against a database of open-license SKILL.md agent skills for Claude Code, Cursor, Codex and other coding agents. It reads manifests such as package.json, pyproject.toml, go.mod and Dockerfile, ranks skills by stack and task fit, and offers a free scan with a paid full curated list, plus a local CLI and an MCP server tool for recommending skills from the editor.
image: https://skillspicker.com/og.png
layout: provider
mcp_servers:
- description: ''
  name: SkillsPicker MCP Server
  slug: https-skillspicker-com-mcp-server
- description: Remote MCP server at skillspicker.com; 3 tools listed.
  name: SkillsPicker MCP Server
  slug: skillspicker
modified: '2026-11-30'
name: SkillsPicker
nav: Providers
network: true
overview: 'SkillsPicker is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Recommend API, and 1 more. Tagged areas include Company, Agent Skills, AI Coding Agents, Developer Tools, and MCP.


  The SkillsPicker catalog on APIs.io includes 1 Spectral governance ruleset.


  SkillsPicker''s developer surface includes CLI, authentication, API reference, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: SkillsPicker Plans Pricing
  plan_count: 2
  slug: skillspicker-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: SkillsPicker Rate Limits
  slug: skillspicker-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SkillsPicker API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: skillspicker-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 35.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.85
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 35.8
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkillsPicker Authentication
  slug: skillspicker-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SkillsPicker Domain Security
  slug: skillspicker-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: recommend-skills-for-a-project
  slug: skillspicker-com-recommend-skills-for-a-project
  url: https://artifacts.apis.io/skillspicker-com/skills/skillspicker-com-recommend-skills-for-a-project.md
slug: skillspicker-com
tags:
- Company
- Agent Skills
- AI Coding Agents
- Developer Tools
- MCP
- Claude Code
website: https://skillspicker.com/
---
