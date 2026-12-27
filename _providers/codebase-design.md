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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Codebase Agentic Access
  operation_count: 71
  slug: codebase-design-agentic-access
  summary_line: 71 operations · 33 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Hosted Streamable HTTP MCP endpoint whose tools call the same v1 API, authenticated with the same API key as a Bearer token or via OAuth (PKCE, dynamic client registration) for claude.ai and ChatGPT c
  name: Codebase MCP Server
  slug: codebase-design-mcp
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Account API from Codebase — 1 operation(s) for account.
  name: Codebase Account API
  slug: codebase-design-account-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Admin API from Codebase — 1 operation(s) for admin.
  name: Codebase Admin API
  slug: codebase-design-admin-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The API Keys API from Codebase — 3 operation(s) for api keys.
  name: Codebase API Keys API
  slug: codebase-design-api-keys-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Billing API from Codebase — 3 operation(s) for billing.
  name: Codebase Billing API
  slug: codebase-design-billing-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Builds API from Codebase — 7 operation(s) for builds.
  name: Codebase Builds API
  slug: codebase-design-builds-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: Builder leaderboard, gallery, upvotes.
  name: Codebase Community API
  slug: codebase-design-community-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Credits API from Codebase — 3 operation(s) for credits.
  name: Codebase Credits API
  slug: codebase-design-credits-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Deploys API from Codebase — 5 operation(s) for deploys.
  name: Codebase Deploys API
  slug: codebase-design-deploys-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Gallery API from Codebase — 4 operation(s) for gallery.
  name: Codebase Gallery API
  slug: codebase-design-gallery-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Health API from Codebase — 1 operation(s) for health.
  name: Codebase Health API
  slug: codebase-design-health-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Inference API from Codebase — 1 operation(s) for inference.
  name: Codebase Inference API
  slug: codebase-design-inference-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Platform API from Codebase — 5 operation(s) for platform.
  name: Codebase Platform API
  slug: codebase-design-platform-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Projects API from Codebase — 12 operation(s) for projects.
  name: Codebase Projects API
  slug: codebase-design-projects-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Prompts API from Codebase — 6 operation(s) for prompts.
  name: Codebase Prompts API
  slug: codebase-design-prompts-api
- baseURL: https://dev.codebase.design
  baseurl_source: declared
  description: The Sessions API from Codebase — 4 operation(s) for sessions.
  name: Codebase Sessions API
  slug: codebase-design-sessions-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/codebase-design/capabilities/codebase-design-capability-edges.yml
  title: Codebase Business Capability Map
  type: CapabilityMap
  url: capabilities/codebase-design-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codebase-design/agentic-access/codebase-design-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codebase-design-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codebase-design/rate-limits/codebase-design-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codebase-design-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codebase-design/plans/codebase-design-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codebase-design-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/rules/codebase-design-rules.yml
  title: ''
  type: Spectral
  url: rules/codebase-design-rules.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/json-ld/codebase-design-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codebase-design-context.jsonld
- group: design
  href: https://artifacts.apis.io/codebase-design/vocabulary/codebase-design-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codebase-design-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codebase-design/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/data-model/codebase-design-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codebase-design-data-model.yml
- group: build
  href: https://artifacts.apis.io/codebase-design/cli/codebase-design-cli.yml
  title: ''
  type: CLI
  url: cli/codebase-design-cli.yml
- group: operate
  href: https://artifacts.apis.io/codebase-design/changelog/codebase-design-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codebase-design-changelog.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/conventions/codebase-design-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codebase-design-conventions.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/conventions/codebase-design-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codebase-design-conventions.yml
- group: start
  href: https://artifacts.apis.io/codebase-design/sandbox/codebase-design-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/codebase-design-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/codebase-design/scopes/codebase-design-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codebase-design-scopes.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/lifecycle/codebase-design-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codebase-design-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/errors/codebase-design-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/codebase-design-error-codes.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/errors/codebase-design-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codebase-design-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codebase-design/conformance/codebase-design-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codebase-design-conformance.yml
- group: other
  href: https://artifacts.apis.io/codebase-design/overlays/codebase-design-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codebase-design-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codebase-design/llms/codebase-design-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codebase-design-llms.txt
- group: build
  href: https://artifacts.apis.io/codebase-design/mcp/codebase-design-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codebase-design-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codebase-design/mcp/codebase-design-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codebase-design-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codebase-design/well-known/codebase-design-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codebase-design-security.txt
- group: agent
  href: https://artifacts.apis.io/codebase-design/well-known/codebase-design-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codebase-design-well-known.yml
- group: other
  href: https://artifacts.apis.io/codebase-design/hosts/codebase-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codebase-design-hosts.yml
- group: build
  href: https://artifacts.apis.io/codebase-design/integrations/codebase-design-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codebase-design-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codebase-design/vendors/codebase-design-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codebase-design-vendors.yml
- group: build
  href: https://artifacts.apis.io/codebase-design/packages/codebase-design-packages.yml
  title: ''
  type: SDKs
  url: packages/codebase-design-packages.yml
- group: build
  href: https://artifacts.apis.io/codebase-design/packages/codebase-design-packages.yml
  title: ''
  type: Packages
  url: packages/codebase-design-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://codebase.design/skills/blog
- group: auth
  href: https://artifacts.apis.io/codebase-design/authentication/codebase-design-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codebase-design-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://codebase.design/
- group: docs
  title: ''
  type: Documentation
  url: https://codebase.design/docs
- group: docs
  title: ''
  type: APIReference
  url: https://codebase.design/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://codebase.design/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://codebase.design/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://codebase.design/pricing
- group: start
  title: ''
  type: Login
  url: https://codebase.design/workspace
- group: auth
  title: ''
  type: Security
  url: https://codebase.design/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codebase.design/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codebase.design/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codebase/codebase-cli
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/mXNTKmN7ay
- group: auth
  href: https://artifacts.apis.io/codebase-design/security/codebase-design-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codebase-design-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codebase-design/security/codebase-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codebase-design-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/codebase-design/terms/codebase-design-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codebase-design-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codebase-design/privacy/codebase-design-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codebase-design-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codebase-design/eligibility/codebase-design-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codebase-design-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codebase-design/ai-preferences/codebase-design-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codebase-design-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codebase-design/data-license/codebase-design-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codebase-design-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codebase/codebase-oss
created: '2026-11-04'
description: 'Codebase (codebase.design) is an AI app builder: users describe an app in text or voice, watch the AI write code, create files and render a live preview in real time, iterate with conversational edits, and then download the full source or deploy it. It runs on open-weight models (Codebase Auto, MiniMax, Kimi, MiMo and others), supports stacks such as vanilla HTML, React, Vue, Svelte and TypeScript, ships an open-source CLI, a Build API, a community template gallery, and a ''Build on Base'' mode for onchain apps on the Base network. It states that prompts and project files are never used to train models.'
image: https://codebase.design/icon-192.png
json_schemas:
- name: BuildHandoff
  property_count: 5
  slug: codebase-design-build-handoff
- name: CommunityLeaderboardRow
  property_count: 12
  slug: codebase-design-community-leaderboard-row
jsonld:
- class_count: 19
  name: Codebase Design Context
  property_count: 61
  slug: codebase-design-context
layout: provider
mcp_servers:
- description: Remote MCP server at codebase.design over streamable HTTP requiring OAuth; 11 tools listed.
  name: Codebase MCP Server
  slug: codebase
modified: '2026-11-04'
name: Codebase
nav: Providers
network: true
overview: 'Codebase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Admin API, API Keys API, and 13 more. Tagged areas include Company, AI App Builder, Code Generation, Developer Tools, and Open-Weight Models.


  The Codebase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Codebase''s developer surface includes CLI, changelog, sandbox, engineering blog, authentication, documentation, API reference, and 45 more developer resources.'
plans:
- name: Codebase Plans Pricing
  plan_count: 4
  slug: codebase-design-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Codebase Rate Limits
  slug: codebase-design-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Codebase API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 5
  slug: codebase-design-rules
scopes:
- name: Codebase Scopes
  scope_count: 14
  slug: codebase-design-scopes
  summary_line: 14 scopes
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.32
  coverage:
    artifact_dirs: 39
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 66.0
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Codebase Authentication
  slug: codebase-design-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Codebase Domain Security
  slug: codebase-design-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Codebase Vulnerability Disclosure
  slug: codebase-design-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: codebase-design-build-and-hand-off-an-app
  slug: codebase-design-build-and-hand-off-an-app
  url: https://artifacts.apis.io/codebase-design/skills/codebase-design-build-and-hand-off-an-app.md
- name: codebase
  slug: codebase-design-provider-skill
  url: https://artifacts.apis.io/codebase-design/skills/codebase-design-provider-skill.md
- name: codebase-design-publish-a-site
  slug: codebase-design-publish-a-site
  url: https://artifacts.apis.io/codebase-design/skills/codebase-design-publish-a-site.md
slug: codebase-design
tags:
- Company
- AI App Builder
- Code Generation
- Developer Tools
- Open-Weight Models
- CLI
- MCP
- Web3
website: https://codebase.design/
---
