---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Skills & Agents Agentic Access
  operation_count: 6
  slug: skillsandagents-co-agentic-access
  summary_line: 6 operations
api_count: 7
apis:
- description: Catalog MCP endpoint for searching the Skills and Agents catalog from an agent. A bearer token is required (OAuth protected resource, scope mcp); anonymous initialize returns 401.
  name: Skills and Agents Catalog MCP
  slug: catalog-mcp
- description: The Agents API from Skills & Agents, for agents.
  name: Skills & Agents Agents API
  slug: skillsandagents-co-agents-api
- description: The Index.json API from Skills & Agents, for index.json.
  name: Skills & Agents Index.json API
  slug: skillsandagents-co-index-json-api
- description: The Plugins API from Skills & Agents, for plugins.
  name: Skills & Agents Plugins API
  slug: skillsandagents-co-plugins-api
- description: The Search API from Skills & Agents, for search.
  name: Skills & Agents Search API
  slug: skillsandagents-co-search-api
- description: The Skills API from Skills & Agents, for skills.
  name: Skills & Agents Skills API
  slug: skillsandagents-co-skills-api
- description: The .well Known API from Skills & Agents, for .well known.
  name: Skills & Agents .well Known API
  slug: skillsandagents-co-well-known-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/skillsandagents-co/agentic-access/skillsandagents-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillsandagents-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skillsandagents-co/plans/skillsandagents-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillsandagents-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/rules/skillsandagents-co-rules.yml
  title: ''
  type: Spectral
  url: rules/skillsandagents-co-rules.yml
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/json-ld/skillsandagents-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skillsandagents-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/vocabulary/skillsandagents-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skillsandagents-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skillsandagents-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/data-model/skillsandagents-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skillsandagents-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/conventions/skillsandagents-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillsandagents-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillsandagents-co/authentication/skillsandagents-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillsandagents-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skillsandagents-co/scopes/skillsandagents-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skillsandagents-co-scopes.yml
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/errors/skillsandagents-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillsandagents-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillsandagents-co/conformance/skillsandagents-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillsandagents-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillsandagents-co/overlays/skillsandagents-co-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillsandagents-co-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillsandagents-co/llms/skillsandagents-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillsandagents-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/skillsandagents-co/well-known/skillsandagents-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillsandagents-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillsandagents-co/hosts/skillsandagents-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillsandagents-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillsandagents-co/integrations/skillsandagents-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillsandagents-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillsandagents-co/vendors/skillsandagents-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillsandagents-co-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://skillsandagents.co/skills/pricing-strategy/
- group: auth
  href: https://artifacts.apis.io/skillsandagents-co/security/skillsandagents-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillsandagents-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillsandagents.co/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skillsandagents.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://skillsandagents.co/news/
- group: operate
  title: ''
  type: Support
  url: https://skillsandagents.co/help/
- group: operate
  title: ''
  type: Contact
  url: https://skillsandagents.co/contact/
- group: company
  title: ''
  type: About
  url: https://skillsandagents.co/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skills-agents-co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skillsandagentsco/
- group: start
  title: ''
  type: SignUp
  url: https://app.skillsandagents.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.skillsandagents.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillsandagents.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillsandagents.co/privacy/
created: '2026-11-30'
description: Skills & Agents (skillsandagents.co, operated by Anlo Ventures LLC DBA Skills and Agents) publishes an open catalog of plain-text skills, ready-made agents and plugins for Claude, ChatGPT, Gemini, Cursor, Copilot and Codex. Each catalog entry has its own page, a readable file and install steps, and the catalog is exposed as JSON indexes, an llms.txt, an RFC 9727 API catalog, an OpenAPI description for listing and searching the catalog, and a token-gated catalog MCP endpoint on app.skillsandagents.co.
image: https://skillsandagents.co/og-default.png
json_schemas:
- name: ArdCatalog
  property_count: 3
  slug: skillsandagents-co-ard-catalog
- name: RootIndex
  property_count: 3
  slug: skillsandagents-co-root-index
- name: SearchRequest
  property_count: 3
  slug: skillsandagents-co-search-request
- name: SearchResponse
  property_count: 3
  slug: skillsandagents-co-search-response
- name: TypeIndex
  property_count: 4
  slug: skillsandagents-co-type-index
jsonld:
- class_count: 7
  name: Skillsandagents Co Context
  property_count: 20
  slug: skillsandagents-co-context
layout: provider
mcp_servers:
- description: Skills & Agents advertises a hosted "Catalog MCP endpoint" in its llms.txt ("Search the catalog from your agent. A token is required."). The endpoint is OAuth-protected (RFC 9728 protected-resource me
  name: Skills and Agents Catalog MCP
  slug: skillsandagents-catalog
modified: '2026-11-30'
name: Skills & Agents
nav: Providers
network: true
overview: 'Skills & Agents is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Agents API, Index.json API, Plugins API, and 4 more. Tagged areas include Company, AI Agents, Agent Skills, Claude, and Plugins.


  The Skills & Agents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skills & Agents'' developer surface includes authentication, pricing, engineering blog, support, signup flow, and 27 more developer resources.'
plans:
- name: Skills & Agents Plans Pricing
  plan_count: 1
  slug: skillsandagents-co-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Skills & Agents Rate Limits
  slug: skillsandagents-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Skills & Agents API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: skillsandagents-co-rules
scopes:
- name: Skills & Agents Scopes
  scope_count: 1
  slug: skillsandagents-co-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 42.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.14
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 20.3
    discoverability: 90.0
    operational_transparency: 4.8
  previous_composite: 44.1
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skills & Agents Authentication
  slug: skillsandagents-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skills & Agents Domain Security
  slug: skillsandagents-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: browse-the-catalog
  slug: skillsandagents-co-browse-the-catalog
  url: https://artifacts.apis.io/skillsandagents-co/skills/skillsandagents-co-browse-the-catalog.md
- name: search-the-catalog
  slug: skillsandagents-co-search-the-catalog
  url: https://artifacts.apis.io/skillsandagents-co/skills/skillsandagents-co-search-the-catalog.md
slug: skillsandagents-co
tags:
- Company
- AI Agents
- Agent Skills
- Claude
- Plugins
- MCP
- Catalog
website: https://skillsandagents.co/
---
