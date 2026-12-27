---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Skilder Agentic Access
  operation_count: 18
  slug: skilder-ai-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 4
apis:
- description: Download published skills as Agent Skills zip packages, one skill or a bundle. The packages import back into Skilder.
  name: Skilder Export API
  slug: skilder-ai-export-api
- description: The API key you are calling with, and this OpenAPI document.
  name: Skilder Meta API
  slug: skilder-ai-meta-api
- description: 'Roles: a named set of skills with its own instructions, shared with any number of teams, or none. Same published and draft lifecycle as skills; the teams are not versioned.'
  name: Skilder Roles API
  slug: skilder-ai-roles-api
- description: 'Skills: the instructions and resources an agent runs. Reads return the published state by default; edits land on your draft until it is published.'
  name: Skilder Skills API
  slug: skilder-ai-skills-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/skilder-ai/agentic-access/skilder-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skilder-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skilder-ai/plans/skilder-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skilder-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/rules/skilder-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/skilder-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/json-ld/skilder-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skilder-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/skilder-ai/vocabulary/skilder-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skilder-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skilder-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/data-model/skilder-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skilder-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/skilder-ai/changelog/skilder-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skilder-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/conventions/skilder-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skilder-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.skilder.ai/en/trust/
- group: operate
  href: https://artifacts.apis.io/skilder-ai/lifecycle/skilder-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skilder-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/lifecycle/skilder-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skilder-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/errors/skilder-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skilder-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skilder-ai/conformance/skilder-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skilder-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/skilder-ai/overlays/skilder-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skilder-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skilder-ai/llms/skilder-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skilder-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/skilder-ai/mcp/skilder-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skilder-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skilder-ai/mcp/skilder-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skilder-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/skilder-ai/well-known/skilder-ai-skilder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skilder-ai-skilder-security.txt
- group: auth
  href: https://artifacts.apis.io/skilder-ai/well-known/skilder-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skilder-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/skilder-ai/well-known/skilder-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skilder-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/skilder-ai/hosts/skilder-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skilder-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/skilder-ai/integrations/skilder-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skilder-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skilder-ai/vendors/skilder-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skilder-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/skilder-ai/packages/skilder-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/skilder-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/skilder-ai/packages/skilder-ai-packages.yml
  title: ''
  type: Packages
  url: packages/skilder-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/skilder-ai/authentication/skilder-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skilder-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skilder-ai/security/skilder-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skilder-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skilder-ai/security/skilder-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skilder-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skilder.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skilder.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skilder.ai/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skilder.ai/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.skilder.ai/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.skilder.ai/en/blog/
- group: other
  title: ''
  type: RSSFeed
  url: https://www.skilder.ai/rss-en.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skilder-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skilder.ai/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.skilder.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.skilder.ai/en/contact/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.skilder.ai/en/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skilder.ai/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skilder.ai/en/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skilderai
created: '2026-11-30'
description: Skilder (published by Skilder SA, a Swiss company limited by shares based in Prilly, Canton of Vaud, founded in 2026) is a skills infrastructure platform for AI agents. Teams turn their know-how into reusable roles and business skills that Claude, ChatGPT, Copilot, Cursor or any MCP-compatible assistant can discover and execute over the Model Context Protocol, with governance, audit and Swiss-hosted data. Skilder also exposes a public REST API, described by an OpenAPI 3.1 document, for calling the platform from your own code.
image: https://www.skilder.ai/skilder-og.png
json_schemas:
- name: RoleColor
  property_count: 0
  slug: skilder-ai-role-color
- name: Role
  property_count: 15
  slug: skilder-ai-role
- name: Skill
  property_count: 12
  slug: skilder-ai-skill
jsonld:
- class_count: 5
  name: Skilder Ai Context
  property_count: 29
  slug: skilder-ai-context
layout: provider
mcp_servers:
- description: 'Skilder''s hosted MCP server. An agent client (Claude, Cursor, Copilot Studio, ChatGPT, Codex CLI or any MCP client) connects over Streamable HTTP, signs in with OAuth in a browser, picks a workspace, '
  name: Skilder MCP Server
  slug: skilder-mcp-server
modified: '2026-11-30'
name: Skilder
nav: Providers
network: true
overview: 'Skilder is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Export API, Meta API, Roles API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Agent Skills.


  The Skilder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skilder''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Skilder Plans Pricing
  plan_count: 4
  slug: skilder-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Skilder Rate Limits
  slug: skilder-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Skilder API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: skilder-ai-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 57.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.66
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 55.2
    discoverability: 90.0
    operational_transparency: 35.7
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skilder Authentication
  slug: skilder-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Skilder Domain Security
  slug: skilder-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Skilder Vulnerability Disclosure
  slug: skilder-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: capture-work-in-skilder
  slug: capture-work-in-skilder
- name: connect-to-skilder
  slug: connect-to-skilder
- name: get-started-with-skilder
  slug: get-started-with-skilder
- name: import-skills-to-skilder
  slug: import-skills-to-skilder
- name: list-or-build-skilder-apps
  slug: list-or-build-skilder-apps
- name: review-skilder-activity
  slug: review-skilder-activity
- name: using-skilder
  slug: using-skilder
slug: skilder-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Agent Skills
- Governance
- Workflow Automation
website: https://www.skilder.ai/
---
