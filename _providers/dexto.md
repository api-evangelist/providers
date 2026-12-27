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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 2
  name: Dexto Agentic Access
  operation_count: 124
  slug: dexto-agentic-access
  summary_line: 124 operations · 68 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Public, keyless read-only JSON registry of discoverable agent skills (GET /registry/v1/skills to list and search, /registry/v1/skills/@handle/slug for one skill, /files/SKILL.md for its instructions).
  name: Dexto Public Skill Registry
  slug: dexto-skill-registry
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Agents API from Dexto, for agents.
  name: Dexto Agents API
  slug: dexto-agents-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Artifacts API from Dexto, for artifacts.
  name: Dexto Artifacts API
  slug: dexto-artifacts-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Automations API from Dexto, for automations.
  name: Dexto Automations API
  slug: dexto-automations-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Billing API from Dexto, for billing.
  name: Dexto Billing API
  slug: dexto-billing-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Data deletions API from Dexto, for data deletions.
  name: Dexto Data deletions API
  slug: dexto-data-deletions-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Data resources API from Dexto, for data resources.
  name: Dexto Data resources API
  slug: dexto-data-resources-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Environments API from Dexto, for environments.
  name: Dexto Environments API
  slug: dexto-environments-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Files API from Dexto, for files.
  name: Dexto Files API
  slug: dexto-files-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Functions API from Dexto, for functions.
  name: Dexto Functions API
  slug: dexto-functions-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Media API from Dexto, for media.
  name: Dexto Media API
  slug: dexto-media-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Models API from Dexto, for models.
  name: Dexto Models API
  slug: dexto-models-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Operator credits API from Dexto, for operator credits.
  name: Dexto Operator credits API
  slug: dexto-operator-credits-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Projects API from Dexto, for projects.
  name: Dexto Projects API
  slug: dexto-projects-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Sandboxes API from Dexto, for sandboxes.
  name: Dexto Sandboxes API
  slug: dexto-sandboxes-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Search API from Dexto, for search.
  name: Dexto Search API
  slug: dexto-search-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Secrets API from Dexto, for secrets.
  name: Dexto Secrets API
  slug: dexto-secrets-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Sites API from Dexto, for sites.
  name: Dexto Sites API
  slug: dexto-sites-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Skills API from Dexto, for skills.
  name: Dexto Skills API
  slug: dexto-skills-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Synced chats API from Dexto, for synced chats.
  name: Dexto Synced chats API
  slug: dexto-synced-chats-api
- baseURL: https://api.dexto.ai
  baseurl_source: declared
  description: The Traces API from Dexto, for traces.
  name: Dexto Traces API
  slug: dexto-traces-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/dexto/agentic-access/dexto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dexto-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dexto/rate-limits/dexto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dexto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dexto/plans/dexto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dexto-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dexto/rules/dexto-rules.yml
  title: ''
  type: Spectral
  url: rules/dexto-rules.yml
- group: design
  href: https://artifacts.apis.io/dexto/json-ld/dexto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dexto-context.jsonld
- group: design
  href: https://artifacts.apis.io/dexto/vocabulary/dexto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dexto-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dexto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dexto/data-model/dexto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dexto-data-model.yml
- group: build
  href: https://artifacts.apis.io/dexto/cli/dexto-cli.yml
  title: ''
  type: CLI
  url: cli/dexto-cli.yml
- group: design
  href: https://artifacts.apis.io/dexto/conventions/dexto-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dexto-conventions.yml
- group: design
  href: https://artifacts.apis.io/dexto/conventions/dexto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dexto-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dexto/scopes/dexto-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dexto-scopes.yml
- group: operate
  href: https://artifacts.apis.io/dexto/lifecycle/dexto-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dexto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dexto/lifecycle/dexto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dexto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dexto/errors/dexto-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dexto-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dexto/errors/dexto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dexto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dexto/conformance/dexto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dexto-conformance.yml
- group: other
  href: https://artifacts.apis.io/dexto/overlays/dexto-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexto-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dexto/llms/dexto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dexto-llms.txt
- group: build
  href: https://artifacts.apis.io/dexto/mcp/dexto-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dexto-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dexto/mcp/dexto-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dexto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dexto/well-known/dexto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dexto-well-known.yml
- group: other
  href: https://artifacts.apis.io/dexto/hosts/dexto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexto-hosts.yml
- group: build
  href: https://artifacts.apis.io/dexto/integrations/dexto-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dexto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dexto/vendors/dexto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dexto-vendors.yml
- group: build
  href: https://artifacts.apis.io/dexto/packages/dexto-packages.yml
  title: ''
  type: SDKs
  url: packages/dexto-packages.yml
- group: build
  href: https://artifacts.apis.io/dexto/packages/dexto-packages.yml
  title: ''
  type: Packages
  url: packages/dexto-packages.yml
- group: auth
  href: https://artifacts.apis.io/dexto/authentication/dexto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dexto-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dexto/security/dexto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dexto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dexto.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dexto.ai/docs/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.dexto.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.dexto.ai/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dexto.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.dexto.ai/support/
- group: operate
  title: ''
  type: FAQ
  url: https://www.dexto.ai/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truffle-ai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/truffle-ai/dexto
- group: start
  title: ''
  type: Login
  url: https://app.dexto.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dexto.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dexto.ai/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dexto_ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/GFzWFAAZcm
created: '2026-12-15'
description: 'Dexto (Truffle AI, Inc., backed by Y Combinator) is the operating system for AI-native companies: give it a goal and a team of AI agents works on it at once, with one shared memory. It ships as a web app (app.dexto.ai), a CLI with cloud commands for agents, automations, deployments, sandboxes, secrets and MCP, plus Telegram and mobile clients and a discoverable catalog of agent skills.'
image: https://www.dexto.ai/og-image.png
json_schemas:
- name: JsonValue
  property_count: 0
  slug: dexto-json-value
jsonld:
- class_count: 1
  name: Dexto Context
  property_count: 1
  slug: dexto-context
layout: provider
mcp_servers:
- description: Dexto's official hosted remote MCP server (Streamable HTTP, OAuth). The tool list below is the provider's own published catalog (docs/mcp/catalog.md, "generated from the server's own tool declarations
  name: Dexto MCP
  slug: dexto-mcp
modified: '2026-12-15'
name: Dexto
nav: Providers
network: true
overview: 'Dexto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agents API, Artifacts API, Automations API, and 18 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Platform, and Automation.


  The Dexto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dexto''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, changelog, pricing, and 37 more developer resources.'
plans:
- name: Dexto Plans Pricing
  plan_count: 7
  slug: dexto-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 17
  name: Dexto Rate Limits
  slug: dexto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Dexto API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 12
  slug: dexto-rules
scopes:
- name: Dexto Scopes
  scope_count: 4
  slug: dexto-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.52
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.6
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Dexto Authentication
  slug: dexto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dexto Domain Security
  slug: dexto-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 7
skills:
- name: move-work-to-dexto
  slug: dexto-move-work-to-dexto
  url: https://artifacts.apis.io/dexto/skills/dexto-move-work-to-dexto.md
- name: dexto
  slug: dexto-provider-skill
  url: https://artifacts.apis.io/dexto/skills/dexto-provider-skill.md
- name: publish-site
  slug: dexto-publish-site
  url: https://artifacts.apis.io/dexto/skills/dexto-publish-site.md
- name: run-cloud-agent
  slug: dexto-run-cloud-agent
  url: https://artifacts.apis.io/dexto/skills/dexto-run-cloud-agent.md
- name: sandbox-execute
  slug: dexto-sandbox-execute
  url: https://artifacts.apis.io/dexto/skills/dexto-sandbox-execute.md
- name: schedule-automation
  slug: dexto-schedule-automation
  url: https://artifacts.apis.io/dexto/skills/dexto-schedule-automation.md
- name: upload-file
  slug: dexto-upload-file
  url: https://artifacts.apis.io/dexto/skills/dexto-upload-file.md
slug: dexto
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Platform
- Automation
- CLI
- MCP
- Agent Skills
website: https://www.dexto.ai/
---
