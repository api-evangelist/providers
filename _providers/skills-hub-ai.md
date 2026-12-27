---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 5
  name: Skills Hub Agentic Access
  operation_count: 177
  slug: skills-hub-ai-agentic-access
  summary_line: 177 operations · 93 acting · 5 human-in-the-loop
api_count: 23
apis:
- description: AI-assisted generation and suggestions.
  name: Skills Hub AI API
  slug: skills-hub-ai-ai-api
- description: OpenAPI spec and this reference.
  name: Skills Hub API Docs API
  slug: skills-hub-ai-api-docs-api
- description: Login, registration, OAuth, and sessions.
  name: Skills Hub Authentication API
  slug: skills-hub-ai-authentication-api
- description: Curated multi-skill bundles.
  name: Skills Hub Bundles API
  slug: skills-hub-ai-bundles-api
- description: Categories, industries, and external skill sources.
  name: Skills Hub Catalog API
  slug: skills-hub-ai-catalog-api
- description: Weekly digest preferences, email unsubscribe, and lead capture.
  name: Skills Hub Email & Digests API
  slug: skills-hub-ai-email-digests-api
- description: Automated skill evaluations.
  name: Skills Hub Evaluations API
  slug: skills-hub-ai-evaluations-api
- description: Model Context Protocol server endpoints.
  name: Skills Hub MCP API
  slug: skills-hub-ai-mcp-api
- description: Per-user notifications.
  name: Skills Hub Notifications API
  slug: skills-hub-ai-notifications-api
- description: Departments, teams, approvals, and onboarding.
  name: Skills Hub Org Hierarchy API
  slug: skills-hub-ai-org-hierarchy-api
- description: Members, roles, and invitations.
  name: Skills Hub Org Members & Invites API
  slug: skills-hub-ai-org-members-invites-api
- description: Install policy (OPEN / ALLOWLIST / BLOCKLIST) and policy-as-code.
  name: Skills Hub Org Policy API
  slug: skills-hub-ai-org-policy-api
- description: An organization's private skill registry.
  name: Skills Hub Org Registry API
  slug: skills-hub-ai-org-registry-api
- description: Reusable org skill templates.
  name: Skills Hub Org Templates API
  slug: skills-hub-ai-org-templates-api
- description: 'Organization workspaces: create, update, settings, analytics.'
  name: Skills Hub Organizations API
  slug: skills-hub-ai-organizations-api
- description: Skill reviews, ratings, and votes.
  name: Skills Hub Reviews API
  slug: skills-hub-ai-reviews-api
- description: Keyword, semantic, and hybrid skill search.
  name: Skills Hub Search API
  slug: skills-hub-ai-search-api
- description: Skill security scan results and grades.
  name: Skills Hub Security Scans API
  slug: skills-hub-ai-security-scans-api
- description: Cosign/SLSA signing, verification, and install bundles.
  name: Skills Hub Signing & Provenance API
  slug: skills-hub-ai-signing-provenance-api
- description: Discover, publish, version, fork, and install skills.
  name: Skills Hub Skills API
  slug: skills-hub-ai-skills-api
- description: Follows, bookmarks, and leaderboards.
  name: Skills Hub Social API
  slug: skills-hub-ai-social-api
- description: Health, readiness, and usage metering.
  name: Skills Hub System API
  slug: skills-hub-ai-system-api
- description: Your account, API keys, preferences, and public profiles.
  name: Skills Hub Users & Profiles API
  slug: skills-hub-ai-users-profiles-api
artifact_total: 35
common:
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/data-model/skills-hub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skills-hub-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/skills-hub-ai/agentic-access/skills-hub-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skills-hub-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skills-hub-ai/rate-limits/skills-hub-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skills-hub-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/rules/skills-hub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/skills-hub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/vocabulary/skills-hub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skills-hub-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skills-hub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/skills-hub-ai/cli/skills-hub-ai-cli.yml
  title: ''
  type: CLI
  url: cli/skills-hub-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/conventions/skills-hub-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/skills-hub-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/conventions/skills-hub-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skills-hub-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skills-hub-ai/authentication/skills-hub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skills-hub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/lifecycle/skills-hub-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skills-hub-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skills-hub-ai/conformance/skills-hub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skills-hub-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/skills-hub-ai/overlays/skills-hub-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skills-hub-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skills-hub-ai/llms/skills-hub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skills-hub-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/skills-hub-ai/mcp/skills-hub-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skills-hub-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skills-hub-ai/mcp/skills-hub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skills-hub-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/skills-hub-ai/well-known/skills-hub-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skills-hub-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/skills-hub-ai/well-known/skills-hub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skills-hub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/skills-hub-ai/hosts/skills-hub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skills-hub-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/skills-hub-ai/integrations/skills-hub-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skills-hub-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skills-hub-ai/vendors/skills-hub-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skills-hub-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/skills-hub-ai/packages/skills-hub-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/skills-hub-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/skills-hub-ai/packages/skills-hub-ai-packages.yml
  title: ''
  type: Packages
  url: packages/skills-hub-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://skills-hub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://skills-hub.ai/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://skills-hub.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://skills-hub.ai/docs/api-reference
- group: build
  title: ''
  type: CLI
  url: https://skills-hub.ai/docs/cli
- group: company
  title: ''
  type: Blog
  url: https://skills-hub.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://skills-hub.ai/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinh2
- group: start
  title: ''
  type: SignUp
  url: https://skills-hub.ai/auth/register
- group: start
  title: ''
  type: Login
  url: https://skills-hub.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skills-hub.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skills-hub.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://skills-hub.ai/security
- group: company
  title: ''
  type: About
  url: https://skills-hub.ai/about
- group: auth
  href: https://artifacts.apis.io/skills-hub-ai/security/skills-hub-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skills-hub-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skills-hub-ai/security/skills-hub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skills-hub-ai-domain-security.yml
created: '2026-11-30'
description: Skills Hub (skills-hub.ai, also called SkillHub) is an open registry and marketplace for AI coding agent skills in the SKILL.md format, operated by Team Bearie LLC. It aggregates Claude skills, Cursor rules, Codex and Copilot instructions and MCP server listings from many public source repositories, and lets developers search, install, version and compose them with the skills-hub CLI (npx @skills-hub-ai/cli). It also offers private organization registries with governance, and a REST API described by an OpenAPI 3.1 document.
image: https://skills-hub.ai/opengraph-image?a5a9928421870cba
json_schemas:
- name: check
  property_count: 0
  slug: skills-hub-ai-check
layout: provider
mcp_servers:
- description: Remote MCP server at api.skills-hub.ai over streamable HTTP; 4 tools listed.
  name: skills-hub.ai MCP server
  slug: skills-hub
modified: '2026-11-30'
name: Skills Hub
nav: Providers
network: true
overview: 'Skills Hub is listed with 23 APIs on the [APIs.io](https://apis.io/) network, including AI API, API Docs API, Authentication API, and 20 more. Tagged areas include Company, AI Agents, Agent Skills, Claude Code, and MCP.


  The Skills Hub catalog on APIs.io includes 1 Spectral governance ruleset.


  Skills Hub''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, engineering blog, changelog, and 32 more developer resources.'
plans:
- name: Skills Hub Plans Pricing
  plan_count: 0
  slug: skills-hub-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Skills Hub Rate Limits
  slug: skills-hub-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Skills Hub API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: skills-hub-ai-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 43.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.94
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 59.9
    discoverability: 90.0
    operational_transparency: 57.1
  previous_composite: 45.9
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skills Hub Authentication
  slug: skills-hub-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skills Hub Domain Security
  slug: skills-hub-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skills Hub Vulnerability Disclosure
  slug: skills-hub-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: browse-mcp-server-listings
  slug: skills-hub-ai-browse-mcp-server-listings
  url: https://artifacts.apis.io/skills-hub-ai/skills/skills-hub-ai-browse-mcp-server-listings.md
- name: discover-and-install-a-skill
  slug: skills-hub-ai-discover-and-install-a-skill
  url: https://artifacts.apis.io/skills-hub-ai/skills/skills-hub-ai-discover-and-install-a-skill.md
- name: vet-a-skill-before-use
  slug: skills-hub-ai-vet-a-skill-before-use
  url: https://artifacts.apis.io/skills-hub-ai/skills/skills-hub-ai-vet-a-skill-before-use.md
slug: skills-hub-ai
tags:
- Company
- AI Agents
- Agent Skills
- Claude Code
- MCP
- Developer Tools
- Registry
- CLI
website: https://skills-hub.ai/
---
