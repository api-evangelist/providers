---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: HeroUI Agentic Access
  operation_count: 83
  slug: heroui-agentic-access
  summary_line: 83 operations · 35 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The Agents API from HeroUI, for agents.
  name: HeroUI Agents API
  slug: heroui-agents-api
- baseURL: https://mcp-api.heroui.com
  baseurl_source: declared
  description: The Components API from HeroUI, for components.
  name: HeroUI Components API
  slug: heroui-components-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The Connection API from HeroUI, for connection.
  name: HeroUI Connection API
  slug: heroui-connection-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: Conversation metadata and message transcripts.
  name: HeroUI Conversations API
  slug: heroui-conversations-api
- baseURL: https://mcp-api.heroui.com
  baseurl_source: declared
  description: The Docs API from HeroUI, for docs.
  name: HeroUI Docs API
  slug: heroui-docs-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The Integration API from HeroUI, for integration.
  name: HeroUI Integration API
  slug: heroui-integration-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: Files and URLs the Agent can search for reference material.
  name: HeroUI Knowledge API
  slug: heroui-knowledge-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The MCP connections API from HeroUI, for mcp connections.
  name: HeroUI MCP connections API
  slug: heroui-mcp-connections-api
- baseURL: https://heroui.com/api/agent
  baseurl_source: declared
  description: The Page API from HeroUI, for page.
  name: HeroUI Page API
  slug: heroui-page-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: Model run status, usage, latency, and tool activity.
  name: HeroUI Runs API
  slug: heroui-runs-api
- baseURL: https://heroui.com/api/agent
  baseurl_source: declared
  description: The Search API from HeroUI, for search.
  name: HeroUI Search API
  slug: heroui-search-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The Skills API from HeroUI, for skills.
  name: HeroUI Skills API
  slug: heroui-skills-api
- baseURL: https://mcp-api.heroui.com
  baseurl_source: declared
  description: The Themes API from HeroUI, for themes.
  name: HeroUI Themes API
  slug: heroui-themes-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: People identified by your Agent integration.
  name: HeroUI Users API
  slug: heroui-users-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The Webhooks API from HeroUI, for webhooks.
  name: HeroUI Webhooks API
  slug: heroui-webhooks-api
- baseURL: https://api.heroui.pro/v1
  baseurl_source: declared
  description: The Workspaces API from HeroUI, for workspaces.
  name: HeroUI Workspaces API
  slug: heroui-workspaces-api
- baseURL: https://heroui.com/api/agent
  baseurl_source: declared
  description: The Health API from HeroUI, for health.
  name: HeroUI Health API
  slug: heroui-health-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/heroui/agentic-access/heroui-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heroui-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/heroui/rate-limits/heroui-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heroui-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heroui/plans/heroui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heroui-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heroui/rules/heroui-rules.yml
  title: ''
  type: Spectral
  url: rules/heroui-rules.yml
- group: design
  href: https://artifacts.apis.io/heroui/json-ld/heroui-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heroui-context.jsonld
- group: design
  href: https://artifacts.apis.io/heroui/vocabulary/heroui-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heroui-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heroui/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heroui/data-model/heroui-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heroui-data-model.yml
- group: design
  href: https://artifacts.apis.io/heroui/components/heroui-components.yml
  title: ''
  type: Components
  url: components/heroui-components.yml
- group: build
  href: https://artifacts.apis.io/heroui/cli/heroui-cli.yml
  title: ''
  type: CLI
  url: cli/heroui-cli.yml
- group: operate
  href: https://artifacts.apis.io/heroui/changelog/heroui-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heroui-changelog.yml
- group: design
  href: https://artifacts.apis.io/heroui/conventions/heroui-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/heroui-conventions.yml
- group: design
  href: https://artifacts.apis.io/heroui/conventions/heroui-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heroui-conventions.yml
- group: auth
  href: https://artifacts.apis.io/heroui/scopes/heroui-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/heroui-scopes.yml
- group: design
  href: https://artifacts.apis.io/heroui/lifecycle/heroui-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heroui-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heroui/errors/heroui-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heroui-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heroui/conformance/heroui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heroui-conformance.yml
- group: other
  href: https://artifacts.apis.io/heroui/overlays/heroui-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heroui-agents-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/heroui/llms/heroui-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heroui-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/heroui/llms/heroui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heroui-llms.txt
- group: build
  href: https://artifacts.apis.io/heroui/mcp/heroui-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/heroui-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/heroui/mcp/heroui-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heroui-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heroui/well-known/heroui-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heroui-well-known.yml
- group: other
  href: https://artifacts.apis.io/heroui/hosts/heroui-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heroui-hosts.yml
- group: build
  href: https://artifacts.apis.io/heroui/integrations/heroui-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heroui-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heroui/vendors/heroui-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heroui-vendors.yml
- group: build
  href: https://artifacts.apis.io/heroui/packages/heroui-packages.yml
  title: ''
  type: SDKs
  url: packages/heroui-packages.yml
- group: build
  href: https://artifacts.apis.io/heroui/packages/heroui-packages.yml
  title: ''
  type: Packages
  url: packages/heroui-packages.yml
- group: auth
  href: https://artifacts.apis.io/heroui/authentication/heroui-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heroui-authentication.yml
- group: auth
  href: https://artifacts.apis.io/heroui/security/heroui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heroui-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heroui.com
- group: docs
  title: ''
  type: Documentation
  url: https://heroui.com/docs/react/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://heroui.com/docs/react/getting-started/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://heroui.pro/docs/agents/api-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://heroui.com/docs/react/releases
- group: company
  title: ''
  type: Blog
  url: https://heroui.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heroui-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://heroui.pro/pricing
- group: operate
  title: ''
  type: Support
  url: https://heroui.com/contact
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/9b6yyZKmH4
- group: operate
  title: ''
  type: Roadmap
  url: https://herouiv3.featurebase.app/roadmap
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.heroui.pro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heroui.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heroui.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/hero_ui
created: '2026-12-16'
description: HeroUI (formerly NextUI; legal entity NextUI Inc., a Y Combinator company) builds open-source UI component libraries for React and React Native built on Tailwind CSS, along with the Tailwind Variants library. Its commercial HeroUI Pro offering adds premium components, templates and HeroUI Agents, an embeddable generative-UI agent product with its own API reference and client tools. HeroUI publishes developer docs, a CLI, an MCP server, agent skills and llms.txt for AI-assisted development.
image: https://heroui.com/images/share-card.jpg
json_schemas:
- name: AgentDefinitionInput
  property_count: 5
  slug: heroui-agent-definition-input
- name: AgentDefinitionPatch
  property_count: 5
  slug: heroui-agent-definition-patch
- name: AgentDefinition
  property_count: 13
  slug: heroui-agent-definition
- name: AgentPage
  property_count: 4
  slug: heroui-agent-page
- name: HealthResponse
  property_count: 3
  slug: heroui-health-response
- name: KnowledgeSourceCreate
  property_count: 5
  slug: heroui-knowledge-source-create
- name: KnowledgeSourceUpdate
  property_count: 7
  slug: heroui-knowledge-source-update
- name: Run
  property_count: 21
  slug: heroui-run
- name: SearchResponse
  property_count: 5
  slug: heroui-search-response
jsonld:
- class_count: 56
  name: Heroui Context
  property_count: 160
  slug: heroui-context
layout: provider
mcp_servers:
- description: HeroUI ships five official MCP servers. Two open-source local stdio packages (@heroui/react-mcp, @heroui/native-mcp) serve HeroUI v3 component docs, source, styles and theme variables. Three remote St
  name: HeroUI MCP servers
  slug: heroui-mcp-servers
modified: '2026-12-16'
name: HeroUI
nav: Providers
network: true
overview: 'HeroUI publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, Components API, Connection API, and 14 more. Tagged areas include Company, UI Components, React, React Native, and Tailwind CSS.


  The HeroUI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HeroUI''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 38 more developer resources.'
plans:
- name: HeroUI Plans Pricing
  plan_count: 8
  slug: heroui-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: HeroUI Rate Limits
  slug: heroui-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: HeroUI API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 7
  slug: heroui-rules
scopes:
- name: HeroUI Scopes
  scope_count: 17
  slug: heroui-scopes
  summary_line: 17 scopes
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.7
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 75.4
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HeroUI Authentication
  slug: heroui-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: HeroUI Domain Security
  slug: heroui-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 8
skills:
- name: add-agent-knowledge
  slug: heroui-add-agent-knowledge
  url: https://artifacts.apis.io/heroui/skills/heroui-add-agent-knowledge.md
- name: configure-agent-webhook
  slug: heroui-configure-agent-webhook
  url: https://artifacts.apis.io/heroui/skills/heroui-configure-agent-webhook.md
- name: connect-mcp-server-to-agent
  slug: heroui-connect-mcp-server-to-agent
  url: https://artifacts.apis.io/heroui/skills/heroui-connect-mcp-server-to-agent.md
- name: create-and-embed-agent
  slug: heroui-create-and-embed-agent
  url: https://artifacts.apis.io/heroui/skills/heroui-create-and-embed-agent.md
- name: diagnose-agent-activity
  slug: heroui-diagnose-agent-activity
  url: https://artifacts.apis.io/heroui/skills/heroui-diagnose-agent-activity.md
- name: look-up-component-docs
  slug: heroui-look-up-component-docs
  url: https://artifacts.apis.io/heroui/skills/heroui-look-up-component-docs.md
- name: search-heroui-docs
  slug: heroui-search-heroui-docs
  url: https://artifacts.apis.io/heroui/skills/heroui-search-heroui-docs.md
- name: sync-knowledge-source
  slug: heroui-sync-knowledge-source
  url: https://artifacts.apis.io/heroui/skills/heroui-sync-knowledge-source.md
slug: heroui
tags:
- Company
- UI Components
- React
- React Native
- Tailwind CSS
- Design Systems
- Open Source
- Generative UI
- AI Agents
website: https://heroui.com
---
