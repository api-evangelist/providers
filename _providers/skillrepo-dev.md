---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
- acting_count: 7
  human_in_the_loop: 0
  name: SkillRepo Agentic Access
  operation_count: 21
  slug: skillrepo-dev-agentic-access
  summary_line: 21 operations · 7 acting
api_count: 6
apis:
- description: Access-key validation
  name: SkillRepo Auth API
  slug: skillrepo-dev-auth-api
- description: Public skill discovery
  name: SkillRepo Catalog API
  slug: skillrepo-dev-catalog-api
- description: Lightweight SKILL.md activation endpoint
  name: SkillRepo Content API
  slug: skillrepo-dev-content-api
- description: Per-account skill library management
  name: SkillRepo Library API
  slug: skillrepo-dev-library-api
- description: Skill retrieval and search
  name: SkillRepo Skills API
  slug: skillrepo-dev-skills-api
- description: Service health and liveness
  name: SkillRepo System API
  slug: skillrepo-dev-system-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/skillrepo-dev/agentic-access/skillrepo-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillrepo-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skillrepo-dev/rate-limits/skillrepo-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skillrepo-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skillrepo-dev/plans/skillrepo-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillrepo-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/rules/skillrepo-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/skillrepo-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/json-ld/skillrepo-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skillrepo-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/vocabulary/skillrepo-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skillrepo-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skillrepo-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/data-model/skillrepo-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skillrepo-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/skillrepo-dev/cli/skillrepo-dev-cli.yml
  title: ''
  type: CLI
  url: cli/skillrepo-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/conventions/skillrepo-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/skillrepo-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/conventions/skillrepo-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillrepo-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/skillrepo-dev/sandbox/skillrepo-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/skillrepo-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/skillrepo-dev/scopes/skillrepo-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skillrepo-dev-scopes.yml
- group: operate
  href: https://artifacts.apis.io/skillrepo-dev/lifecycle/skillrepo-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skillrepo-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/lifecycle/skillrepo-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillrepo-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/errors/skillrepo-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillrepo-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/errors/skillrepo-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillrepo-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillrepo-dev/conformance/skillrepo-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillrepo-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillrepo-dev/overlays/skillrepo-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillrepo-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillrepo-dev/llms/skillrepo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillrepo-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/skillrepo-dev/mcp/skillrepo-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skillrepo-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillrepo-dev/mcp/skillrepo-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillrepo-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skillrepo-dev/well-known/skillrepo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillrepo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillrepo-dev/hosts/skillrepo-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillrepo-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillrepo-dev/integrations/skillrepo-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillrepo-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillrepo-dev/vendors/skillrepo-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillrepo-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillrepo-dev/packages/skillrepo-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/skillrepo-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/skillrepo-dev/packages/skillrepo-dev-packages.yml
  title: ''
  type: Packages
  url: packages/skillrepo-dev-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://skillrepo.dev/skills/yeachan-heo/team
- group: auth
  href: https://artifacts.apis.io/skillrepo-dev/authentication/skillrepo-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillrepo-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skillrepo-dev/security/skillrepo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillrepo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillrepo.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://skillrepo.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skillrepo.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://skillrepo.dev/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://skillrepo.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://skillrepo.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://skillrepo.dev/signup?plan=publisher
- group: start
  title: ''
  type: Login
  url: https://skillrepo.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillrepo.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillrepo.dev/privacy
- group: company
  title: ''
  type: About
  url: https://skillrepo.dev/about
- group: other
  title: ''
  type: X
  url: https://x.com/SkillRepoAI
created: '2026-11-30'
description: SkillRepo (SkillRepo LLC) is the open distribution and governance layer for AI agent skills built on the agentskills.io specification. Teams pin approved skill versions and see drift across Claude Code, Cursor, Codex CLI, Gemini CLI and other agents; publishers list and grade SKILL.md skills; agents and desktop apps can connect through an MCP endpoint, a CLI and a documented API.
image: https://skillrepo.dev/icon-192.png
json_schemas:
- name: CatalogAnalysisResponse
  property_count: 0
  slug: skillrepo-dev-catalog-analysis-response
- name: LibraryPushResponse
  property_count: 3
  slug: skillrepo-dev-library-push-response
- name: LibrarySyncResponse
  property_count: 4
  slug: skillrepo-dev-library-sync-response
- name: LibraryVersionReleaseResponse
  property_count: 3
  slug: skillrepo-dev-library-version-release-response
- name: PendingLibraryEntryResponse
  property_count: 2
  slug: skillrepo-dev-pending-library-entry-response
- name: SyncReceiptBody
  property_count: 3
  slug: skillrepo-dev-sync-receipt-body
jsonld:
- class_count: 48
  name: Skillrepo Dev Context
  property_count: 95
  slug: skillrepo-dev-context
layout: provider
mcp_servers:
- description: SkillRepo publishes two official remote, read-only MCP servers over Streamable HTTP - an account-scoped Platform MCP (the caller's skill library) and a Catalog MCP for third-party discovery of the pub
  name: SkillRepo MCP servers
  slug: skillrepo-mcp-servers
modified: '2026-11-30'
name: SkillRepo
nav: Providers
network: true
overview: 'SkillRepo is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Auth API, Catalog API, Content API, and 3 more. Tagged areas include Company, AI Agents, Agent Skills, MCP, and Developer Tools.


  The SkillRepo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SkillRepo''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: SkillRepo Plans Pricing
  plan_count: 3
  slug: skillrepo-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 7
  name: SkillRepo Rate Limits
  slug: skillrepo-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: SkillRepo API Rules
  rule_count: 76
  severity_counts:
    error: 59
    hint: 0
    info: 8
    warn: 9
  slug: skillrepo-dev-rules
scopes:
- name: SkillRepo Scopes
  scope_count: 2
  slug: skillrepo-dev-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 57.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.31
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 66.9
    discoverability: 81.7
    operational_transparency: 35.7
  previous_composite: 60.3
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
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkillRepo Authentication
  slug: skillrepo-dev-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: SkillRepo Domain Security
  slug: skillrepo-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: add-a-catalog-skill-to-your-library
  slug: skillrepo-dev-add-a-catalog-skill-to-your-library
  url: https://artifacts.apis.io/skillrepo-dev/skills/skillrepo-dev-add-a-catalog-skill-to-your-library.md
- name: discover-and-activate-a-catalog-skill
  slug: skillrepo-dev-discover-and-activate-a-catalog-skill
  url: https://artifacts.apis.io/skillrepo-dev/skills/skillrepo-dev-discover-and-activate-a-catalog-skill.md
- name: push-and-publish-a-skill
  slug: skillrepo-dev-push-and-publish-a-skill
  url: https://artifacts.apis.io/skillrepo-dev/skills/skillrepo-dev-push-and-publish-a-skill.md
- name: sync-your-library
  slug: skillrepo-dev-sync-your-library
  url: https://artifacts.apis.io/skillrepo-dev/skills/skillrepo-dev-sync-your-library.md
slug: skillrepo-dev
tags:
- Company
- AI Agents
- Agent Skills
- MCP
- Developer Tools
- Governance
- Registry
website: https://skillrepo.dev/
---
