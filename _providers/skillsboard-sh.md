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
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Skills Board Agentic Access
  operation_count: 10
  slug: skillsboard-sh-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 5
apis:
- description: The Check API from Skills Board, for check.
  name: Skills Board Check API
  slug: skillsboard-sh-check-api
- description: The Health API from Skills Board, for health.
  name: Skills Board Health API
  slug: skillsboard-sh-health-api
- description: The Mcp API from Skills Board, for mcp.
  name: Skills Board MCP API
  slug: skillsboard-sh-mcp-api
- description: The Server.json API from Skills Board, for server.json.
  name: Skills Board Server.json API
  slug: skillsboard-sh-server-json-api
- description: The .well Known API from Skills Board, for .well known.
  name: Skills Board .well Known API
  slug: skillsboard-sh-well-known-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/skillsboard-sh/agentic-access/skillsboard-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillsboard-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skillsboard-sh/rate-limits/skillsboard-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skillsboard-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skillsboard-sh/plans/skillsboard-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillsboard-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/rules/skillsboard-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/skillsboard-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/json-ld/skillsboard-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skillsboard-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/vocabulary/skillsboard-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skillsboard-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skillsboard-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/data-model/skillsboard-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skillsboard-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/conventions/skillsboard-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillsboard-sh-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.skillsboard.sh/developers#deprecation-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.skillsboard.sh/api/health
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/lifecycle/skillsboard-sh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillsboard-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/errors/skillsboard-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillsboard-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillsboard-sh/conformance/skillsboard-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillsboard-sh-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillsboard-sh/overlays/skillsboard-sh-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillsboard-sh-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillsboard-sh/llms/skillsboard-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillsboard-sh-llms.txt
- group: build
  href: https://artifacts.apis.io/skillsboard-sh/mcp/skillsboard-sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillsboard-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillsboard-sh/mcp/skillsboard-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillsboard-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skillsboard-sh/well-known/skillsboard-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillsboard-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillsboard-sh/hosts/skillsboard-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillsboard-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillsboard-sh/integrations/skillsboard-sh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillsboard-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillsboard-sh/vendors/skillsboard-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillsboard-sh-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.skillsboard.sh/guides/onboard-new-teammate-ai-skills-checklist
- group: auth
  href: https://artifacts.apis.io/skillsboard-sh/scopes/skillsboard-sh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skillsboard-sh-scopes.yml
- group: auth
  href: https://artifacts.apis.io/skillsboard-sh/authentication/skillsboard-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillsboard-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skillsboard-sh/security/skillsboard-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillsboard-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skillsboard.sh/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.skillsboard.sh/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.skillsboard.sh/developers
- group: docs
  title: ''
  type: Guides
  url: https://www.skillsboard.sh/resources
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.skillsboard.sh/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skillsboard.sh/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.skillsboard.sh/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.skillsboard.sh/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.skillsboard.sh/contact
- group: company
  title: ''
  type: About
  url: https://www.skillsboard.sh/about
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/TommyBez/skillsboard
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TommyBez/skillsboard/issues
- group: auth
  title: ''
  type: Security
  url: https://github.com/TommyBez/skillsboard/security/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skillsboard.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skillsboard.sh/privacy
created: '2026-11-30'
description: Skills Board (skillsboard.sh) is a free, open-source, agent-native skills registry for teams. It gives a team one searchable library for its AI agent skills (SKILL.md files and collections), keeping the original source, install commands and downloadable files in one place. Its programmatic surface is a Model Context Protocol (MCP) server secured with OAuth, through which an MCP-compatible agent can search saved skills and collections, fetch install commands, inspect GitHub repositories for skills and, with write access, save and organize skills, plus a public format-check endpoint that validates SKILL.md files against the Agent Skills specification.
image: https://www.skillsboard.sh/icon.svg
json_schemas:
- name: API catalog linkset (RFC 9727)
  property_count: 1
  slug: skillsboard-sh-api-catalog
- name: Agentic Resource Discovery manifest
  property_count: 3
  slug: skillsboard-sh-ard-catalog
- name: Authorization server metadata (RFC 8414)
  property_count: 10
  slug: skillsboard-sh-authorization-server-metadata
- name: MCP Server Card (SEP-1649)
  property_count: 6
  slug: skillsboard-sh-mcp-server-card
- name: Protected resource metadata (RFC 9728)
  property_count: 6
  slug: skillsboard-sh-protected-resource-metadata
- name: SKILL.md format check report
  property_count: 7
  slug: skillsboard-sh-skill-check-report
jsonld:
- class_count: 18
  name: Skillsboard Sh Context
  property_count: 61
  slug: skillsboard-sh-context
layout: provider
mcp_servers:
- description: Official remote MCP server for Skills Board (registry name io.github.TommyBez/skillsboard). Streamable HTTP, OAuth 2.0 authorization code + PKCE with dynamic client registration (RFC 7591); tokens are
  name: Skills Board MCP Server
  slug: skills-board-mcp-server
modified: '2026-11-30'
name: Skills Board
nav: Providers
network: true
overview: 'Skills Board is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Check API, Health API, MCP API, and 2 more. Tagged areas include Company, AI Agents, Agent Skills, MCP, and Skills Registry.


  The Skills Board catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skills Board''s developer surface includes getting-started guide, authentication, documentation, pricing, signup flow, support, and 35 more developer resources.'
plans:
- name: Skills Board Plans Pricing
  plan_count: 2
  slug: skillsboard-sh-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Skills Board Rate Limits
  slug: skillsboard-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Skills Board API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 5
  slug: skillsboard-sh-rules
scopes:
- name: Skills Board Scopes
  scope_count: 6
  slug: skillsboard-sh-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 56.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.74
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 53.5
    discoverability: 90.0
    operational_transparency: 54.8
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skills Board Authentication
  slug: skillsboard-sh-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Skills Board Domain Security
  slug: skillsboard-sh-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: check-skill-md-format
  slug: skillsboard-sh-check-skill-md-format
  url: https://artifacts.apis.io/skillsboard-sh/skills/skillsboard-sh-check-skill-md-format.md
- name: connect-skills-board-mcp
  slug: skillsboard-sh-connect-mcp-server
  url: https://artifacts.apis.io/skillsboard-sh/skills/skillsboard-sh-connect-mcp-server.md
- name: team-skill-library
  slug: skillsboard-sh-team-skill-library
  url: https://artifacts.apis.io/skillsboard-sh/skills/skillsboard-sh-team-skill-library.md
slug: skillsboard-sh
tags:
- Company
- AI Agents
- Agent Skills
- MCP
- Skills Registry
- Open Source
- Developer Tools
website: https://www.skillsboard.sh/
---
