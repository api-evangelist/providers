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
  - rate-limits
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 0
  name: Gauge Agentic Access
  operation_count: 179
  slug: gauge-agentic-access
  summary_line: 179 operations · 94 acting
api_count: 2
apis:
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Agent Experience API from Gauge, for agent experience.
  name: Gauge Agent Experience API
  slug: gauge-agent-experience-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Agent Preference API from Gauge, for agent preference.
  name: Gauge Agent Preference API
  slug: gauge-agent-preference-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The AI Traffic API from Gauge, for ai traffic.
  name: Gauge AI Traffic API
  slug: gauge-ai-traffic-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Analytics API from Gauge, for analytics.
  name: Gauge Analytics API
  slug: gauge-analytics-api
- baseURL: https://app.withgauge.com/api/v1
  baseurl_source: declared
  description: Individual AI answers and the citations in them.
  name: Gauge Answers API
  slug: gauge-answers-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Authentication API from Gauge, for authentication.
  name: Gauge Authentication API
  slug: gauge-authentication-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Batches API from Gauge, for batches.
  name: Gauge Batches API
  slug: gauge-batches-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Billing API from Gauge, for billing.
  name: Gauge Billing API
  slug: gauge-billing-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Brands API from Gauge, for brands.
  name: Gauge Brands API
  slug: gauge-brands-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Checkpoints API from Gauge, for checkpoints.
  name: Gauge Checkpoints API
  slug: gauge-checkpoints-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Credentials API from Gauge, for credentials.
  name: Gauge Credentials API
  slug: gauge-credentials-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Execution targets API from Gauge, for execution targets.
  name: Gauge Execution targets API
  slug: gauge-execution-targets-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Feedback API from Gauge, for feedback.
  name: Gauge Feedback API
  slug: gauge-feedback-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Issues API from Gauge, for issues.
  name: Gauge Issues API
  slug: gauge-issues-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The MCP servers API from Gauge, for mcp servers.
  name: Gauge MCP servers API
  slug: gauge-mcp-servers-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Optimizations API from Gauge, for optimizations.
  name: Gauge Optimizations API
  slug: gauge-optimizations-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Organizations API from Gauge, for organizations.
  name: Gauge Organizations API
  slug: gauge-organizations-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Personas API from Gauge, for personas.
  name: Gauge Personas API
  slug: gauge-personas-api
- baseURL: https://app.withgauge.com/api/v1
  baseurl_source: declared
  description: Tracked prompts, their topics, tracking type, and tags.
  name: Gauge Prompts API
  slug: gauge-prompts-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Provider keys API from Gauge, for provider keys.
  name: Gauge Provider keys API
  slug: gauge-provider-keys-api
- baseURL: https://app.withgauge.com/api/v1
  baseurl_source: declared
  description: Aggregate AI visibility reports.
  name: Gauge Query API
  slug: gauge-query-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Repositories API from Gauge, for repositories.
  name: Gauge Repositories API
  slug: gauge-repositories-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Runs API from Gauge, for runs.
  name: Gauge Runs API
  slug: gauge-runs-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Skills API from Gauge, for skills.
  name: Gauge Skills API
  slug: gauge-skills-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Tags API from Gauge, for tags.
  name: Gauge Tags API
  slug: gauge-tags-api
- baseURL: https://agents.withgauge.com
  baseurl_source: declared
  description: The Test browsers API from Gauge, for test browsers.
  name: Gauge Test browsers API
  slug: gauge-test-browsers-api
- baseURL: https://app.withgauge.com/api/v1
  baseurl_source: declared
  description: Topics group tracked prompts within a category.
  name: Gauge Topics API
  slug: gauge-topics-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/gauge/agentic-access/gauge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gauge-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gauge/rate-limits/gauge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gauge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gauge/plans/gauge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gauge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gauge/rules/gauge-rules.yml
  title: ''
  type: Spectral
  url: rules/gauge-rules.yml
- group: design
  href: https://artifacts.apis.io/gauge/json-ld/gauge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gauge-context.jsonld
- group: design
  href: https://artifacts.apis.io/gauge/vocabulary/gauge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gauge-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gauge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gauge/data-model/gauge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gauge-data-model.yml
- group: build
  href: https://artifacts.apis.io/gauge/cli/gauge-cli.yml
  title: ''
  type: CLI
  url: cli/gauge-cli.yml
- group: operate
  href: https://artifacts.apis.io/gauge/changelog/gauge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gauge-changelog.yml
- group: design
  href: https://artifacts.apis.io/gauge/conventions/gauge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gauge-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gauge/lifecycle/gauge-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gauge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gauge/lifecycle/gauge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gauge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gauge/errors/gauge-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gauge-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gauge/errors/gauge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gauge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gauge/conformance/gauge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gauge-conformance.yml
- group: other
  href: https://artifacts.apis.io/gauge/overlays/gauge-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gauge-agents-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gauge/llms/gauge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gauge-llms.txt
- group: other
  href: https://artifacts.apis.io/gauge/a2a/gauge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gauge-a2a.yml
- group: build
  href: https://artifacts.apis.io/gauge/mcp/gauge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gauge-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gauge/mcp/gauge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gauge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gauge/well-known/gauge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gauge-well-known.yml
- group: other
  href: https://artifacts.apis.io/gauge/hosts/gauge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gauge-hosts.yml
- group: build
  href: https://artifacts.apis.io/gauge/integrations/gauge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gauge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gauge/vendors/gauge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gauge-vendors.yml
- group: build
  href: https://artifacts.apis.io/gauge/packages/gauge-packages.yml
  title: ''
  type: SDKs
  url: packages/gauge-packages.yml
- group: build
  href: https://artifacts.apis.io/gauge/packages/gauge-packages.yml
  title: ''
  type: Packages
  url: packages/gauge-packages.yml
- group: auth
  href: https://artifacts.apis.io/gauge/authentication/gauge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gauge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gauge/security/gauge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gauge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withgauge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withgauge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withgauge.com/chat/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withgauge.com/agents/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.withgauge.com/resources/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.withgauge.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.withgauge.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withgauge.com/pricing/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.withgauge.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gauge-sh
- group: other
  title: ''
  type: Leadership
  url: https://www.withgauge.com/team/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withgauge.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withgauge.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withgauge
- group: other
  title: ''
  type: X
  url: https://x.com/gauge_sh
created: '2026-12-16'
description: Gauge (withgauge.com) is a Y Combinator-backed Agent-Led Growth platform for developer tools. Gauge Chat measures and improves AI search visibility (AEO/GEO), tracking prompts, sentiment and competitor mentions across AI assistants, while Gauge Agents measures which developer tools coding agents choose and whether they can use an API, SDK, CLI or MCP server successfully. Gauge publishes a REST API, a CLI and a Gauge MCP server so its data can be used from assistants, terminals and coding agents.
image: https://www.withgauge.com/apple-icon.png
json_schemas:
- name: AnswerDetail
  property_count: 11
  slug: gauge-answer-detail
- name: BulkPromptPatch
  property_count: 3
  slug: gauge-bulk-prompt-patch
- name: CreatePromptsOut
  property_count: 3
  slug: gauge-create-prompts-out
- name: PromptOut
  property_count: 7
  slug: gauge-prompt-out
- name: QueryIn
  property_count: 9
  slug: gauge-query-in
- name: QueryOut
  property_count: 7
  slug: gauge-query-out
jsonld:
- class_count: 52
  name: Gauge Context
  property_count: 95
  slug: gauge-context
layout: provider
mcp_servers:
- description: 'Gauge runs one remote Model Context Protocol server for both Gauge Chat and Gauge Agents. Clients connect over HTTP with OAuth (default, interactive) or an organization API key sent as "Authorization:'
  name: Gauge MCP
  slug: gauge-mcp
modified: '2026-12-16'
name: Gauge
nav: Providers
network: true
overview: 'Gauge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agent Experience API, Agent Preference API, AI Traffic API, and 24 more. Tagged areas include Company, AI Search Visibility, Answer Engine Optimization, Agent Experience, and Developer Tools.


  The Gauge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gauge''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: Gauge Plans Pricing
  plan_count: 5
  slug: gauge-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Gauge Rate Limits
  slug: gauge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Gauge API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 10
  slug: gauge-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.72
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.5
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 80.8
    developer_ergonomics: 59.9
    discoverability: 86.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gauge Authentication
  slug: gauge-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gauge Domain Security
  slug: gauge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: gauge-measure-agent-preference
  slug: gauge-measure-agent-preference
  url: https://artifacts.apis.io/gauge/skills/gauge-measure-agent-preference.md
- name: gauge-run-agent-eval
  slug: gauge-run-agent-eval
  url: https://artifacts.apis.io/gauge/skills/gauge-run-agent-eval.md
- name: gauge-track-ai-visibility-prompts
  slug: gauge-track-ai-visibility-prompts
  url: https://artifacts.apis.io/gauge/skills/gauge-track-ai-visibility-prompts.md
slug: gauge
tags:
- Company
- AI Search Visibility
- Answer Engine Optimization
- Agent Experience
- Developer Tools
- Coding Agents
- MCP
website: https://www.withgauge.com/
---
