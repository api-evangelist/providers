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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://maxaeo.ai/geoapi/geodata/developer
  baseurl_source: declared
  description: Submit a question to a chosen AI platform, poll the asynchronous task, and read the raw answer, cited sources, share link and search steps; cancel queued tasks, retry failed crawls, and read monitored
  name: MaxAEO AI Visibility API
  slug: ai-visibility-api
- description: Hosted Streamable HTTP MCP server exposing the task tools and read-only brand data tools, with OAuth (PKCE, dynamic client registration) or API key auth. Listed in the MCP Registry as ai.maxaeo/ai-vis
  name: MaxAEO AI Visibility MCP Server
  slug: mcp-server
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/maxaeo-ai/integrations/maxaeo-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/maxaeo-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/maxaeo-ai/authentication/maxaeo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxaeo-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/maxaeo-ai/rate-limits/maxaeo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxaeo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maxaeo-ai/plans/maxaeo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxaeo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/rules/maxaeo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/maxaeo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/json-ld/maxaeo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maxaeo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/vocabulary/maxaeo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maxaeo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maxaeo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/data-model/maxaeo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maxaeo-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/maxaeo-ai/cli/maxaeo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/maxaeo-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/conventions/maxaeo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maxaeo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/maxaeo-ai/scopes/maxaeo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/maxaeo-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/errors/maxaeo-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/maxaeo-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/maxaeo-ai/conformance/maxaeo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maxaeo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maxaeo-ai/llms/maxaeo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxaeo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/maxaeo-ai/mcp/maxaeo-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/maxaeo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/maxaeo-ai/mcp/maxaeo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maxaeo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/maxaeo-ai/well-known/maxaeo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maxaeo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/maxaeo-ai/hosts/maxaeo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maxaeo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/maxaeo-ai/packages/maxaeo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/maxaeo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/maxaeo-ai/packages/maxaeo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/maxaeo-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/maxaeo-ai/security/maxaeo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxaeo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxaeo.ai
- group: other
  title: ''
  type: APIsJSON
  url: https://maxaeo.ai/apis.json
- group: commercial
  title: ''
  type: Pricing
  url: https://maxaeo.ai/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://maxaeo.ai/docs/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://maxaeo.ai/docs/developers/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://maxaeo.ai/docs/developers/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://maxaeo.ai/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://maxaeo.ai/ai-visibility-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://maxaeo.ai/developers/pricing
- group: company
  title: ''
  type: Blog
  url: https://maxaeo.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maxaeo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maxaeo.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maxaeo.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://maxaeo.ai/contact/
- group: company
  title: ''
  type: About
  url: https://maxaeo.ai/about/
created: '2026-12-18'
description: MaxAEO is an AI search visibility (AEO/GEO) platform that tracks how AI assistants describe and recommend brands. Its AI Visibility API and hosted MCP server ask ChatGPT, Gemini, Perplexity, Claude, Copilot, Grok, Google AI Mode and Google AI Overviews a question and return the answer as Markdown, the cited source URLs, the engine share link and its search steps -- a monitoring and analysis layer, not a model relay -- plus read-only access to the brand data monitored on the MaxAEO dashboard. Usage is billed in prepaid credits per successful answer.
image: https://maxaeo.ai/web-app-manifest-512x512.png
json_schemas:
- name: PostGeoapiGeodataDeveloperPlatformsGetResponse
  property_count: 12
  slug: maxaeo-ai-post-geoapi-geodata-developer-platforms-get-response
- name: PostGeoapiGeodataDeveloperTaskCancelResponse
  property_count: 3
  slug: maxaeo-ai-post-geoapi-geodata-developer-task-cancel-response
- name: PostGeoapiGeodataDeveloperTaskGetResponse
  property_count: 22
  slug: maxaeo-ai-post-geoapi-geodata-developer-task-get-response
- name: PostGeoapiGeodataDeveloperTaskKeyListResponse
  property_count: 18
  slug: maxaeo-ai-post-geoapi-geodata-developer-task-key-list-response
- name: PostGeoapiGeodataDeveloperTaskRetryResponse
  property_count: 4
  slug: maxaeo-ai-post-geoapi-geodata-developer-task-retry-response
- name: PostGeoapiGeodataDeveloperTaskSubmitRequest
  property_count: 7
  slug: maxaeo-ai-post-geoapi-geodata-developer-task-submit-request
jsonld:
- class_count: 13
  name: Maxaeo Ai Context
  property_count: 62
  slug: maxaeo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at maxaeo.ai requiring OAuth; 15 tools listed.
  name: MaxAEO AI Visibility MCP server
  slug: maxaeo-ai-visibility-mcp-server
modified: '2026-12-23'
name: MaxAEO
nav: Providers
network: true
overview: 'MaxAEO is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including AI Visibility API, and 1 more. Tagged areas include AI Visibility, Answer Engine Optimization, Generative Engine Optimization, Brand Monitoring, and MCP.


  The MaxAEO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MaxAEO''s developer surface includes authentication, CLI, pricing, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: MaxAEO Plans Pricing
  plan_count: 5
  slug: maxaeo-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: MaxAEO Rate Limits
  slug: maxaeo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: MaxAEO API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: maxaeo-ai-rules
scopes:
- name: MaxAEO Scopes
  scope_count: 2
  slug: maxaeo-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 46.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.71
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MaxAEO Authentication
  slug: maxaeo-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MaxAEO Domain Security
  slug: maxaeo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ask-ai-platform
  slug: maxaeo-ai-ask-ai-platform
  url: https://artifacts.apis.io/maxaeo-ai/skills/maxaeo-ai-ask-ai-platform.md
slug: maxaeo-ai
tags:
- AI Visibility
- Answer Engine Optimization
- Generative Engine Optimization
- Brand Monitoring
- MCP
- Search
- Marketing
website: https://maxaeo.ai
---
