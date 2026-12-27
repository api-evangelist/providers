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
  - sandbox
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gravity Agentic Access
  operation_count: 2
  slug: trygravity-ai-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Advertiser Dashboard API for reading reports and managing campaigns, ad groups, ads, targeting and pixels over REST with an advertiser API key.
  name: Gravity Advertiser API
  slug: gravity-advertiser-api
- description: Publisher Dashboard API for reading earnings, activity, device, geography and user analytics and creating placements, using the publisher legacy API key.
  name: Gravity Publisher API
  slug: gravity-publisher-api
- description: 'Recommends the best developer service for a task (search) or in-stock consumer products (shop search) with reasons and tracked links, for agents and AI platforms; includes agent checkout and purchase '
  name: Gravity Index API
  slug: gravity-index-api
- description: Server-side Conversions API (CAPI) that receives confirmed conversion events from an advertiser backend or from webhook destinations such as Segment, PostHog and Cal.com.
  name: Gravity Conversions API
  slug: gravity-conversions-api
- description: OpenAI-compatible chat completions endpoint for AI platforms piloting ad-funded inference, keyed with a separate inference key and tied to ad requests per session.
  name: Gravity Inference API
  slug: gravity-inference-api
- description: Hosted MCP server that exposes advertiser and publisher reporting and dashboard actions as tools, authenticated with an API key or OAuth sign-in through the Claude connector.
  name: Gravity Dashboard MCP Server
  slug: gravity-dashboard-mcp-server
- baseURL: https://server.trygravity.ai
  baseurl_source: declared
  description: Request contextual ads based on conversation context.
  name: Gravity Ads API
  slug: trygravity-ai-ads-api
- baseURL: https://server.trygravity.ai
  baseurl_source: declared
  description: Service health and status.
  name: Gravity Health API
  slug: trygravity-ai-health-api
artifact_total: 23
asyncapis:
- description: ''
  name: Trygravity Ai Webhooks Catalog
  slug: trygravity-ai-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/trygravity-ai/agentic-access/trygravity-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trygravity-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trygravity-ai/rate-limits/trygravity-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trygravity-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trygravity-ai/plans/trygravity-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trygravity-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/rules/trygravity-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trygravity-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/json-ld/trygravity-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trygravity-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trygravity-ai/vocabulary/trygravity-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trygravity-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trygravity-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/asyncapi/trygravity-ai-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/trygravity-ai-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/data-model/trygravity-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trygravity-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/components/trygravity-ai-components.yml
  title: ''
  type: Components
  url: components/trygravity-ai-components.yml
- group: build
  href: https://artifacts.apis.io/trygravity-ai/cli/trygravity-ai-cli.yml
  title: ''
  type: CLI
  url: cli/trygravity-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/trygravity-ai/changelog/trygravity-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trygravity-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/conventions/trygravity-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trygravity-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/conventions/trygravity-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trygravity-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/trygravity-ai/sandbox/trygravity-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trygravity-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trygravity-ai/authentication/trygravity-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trygravity-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trygravity-ai/scopes/trygravity-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trygravity-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/trygravity-ai/lifecycle/trygravity-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trygravity-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/lifecycle/trygravity-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trygravity-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/errors/trygravity-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trygravity-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/errors/trygravity-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trygravity-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trygravity-ai/conformance/trygravity-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trygravity-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trygravity-ai/llms/trygravity-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trygravity-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/trygravity-ai/a2a/trygravity-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trygravity-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/trygravity-ai/mcp/trygravity-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trygravity-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trygravity-ai/mcp/trygravity-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trygravity-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trygravity-ai/well-known/trygravity-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trygravity-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/trygravity-ai/well-known/trygravity-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trygravity-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trygravity-ai/hosts/trygravity-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trygravity-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/trygravity-ai/integrations/trygravity-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trygravity-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trygravity-ai/vendors/trygravity-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trygravity-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/trygravity-ai/packages/trygravity-ai-packages.yml
  title: ''
  type: Packages
  url: packages/trygravity-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trygravity.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.trygravity.com/help/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.trygravity.com
- group: auth
  href: https://artifacts.apis.io/trygravity-ai/security/trygravity-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trygravity-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trygravity-ai/security/trygravity-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trygravity-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trygravity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trygravity.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trygravity.com/api-reference/advertiser/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trygravity.com/ai-platforms/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.trygravity.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.trygravity.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Try-Gravity
- group: start
  title: ''
  type: SignUp
  url: https://app.trygravity.com/advertiser/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trygravity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trygravity.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trygravity.com/advertising-costs
- group: other
  title: ''
  type: Subprocessors
  url: https://www.trygravity.com/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.trygravity.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trygravity.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.trygravity.com/dpa
created: '2026-12-24'
description: 'Gravity (IRIS Inc., doing business as Gravity) is the ad network for AI. It serves contextual sponsored suggestions inside AI-generated responses: AI platforms and chat apps request ads per conversation turn and earn per impression, advertisers run CPM and CPA campaigns, and the Gravity Index recommends developer services and in-stock products to coding and shopping agents. Developers integrate through the Ad API, the Advertiser and Publisher Dashboard APIs, the Conversions API, an OpenAI-compatible Inference API, a hosted dashboard MCP server, a Gravity Index MCP server, and JavaScript, React, React Native, Python, iOS and Android SDKs.'
image: https://www.trygravity.com/og-image.png
json_schemas:
- name: Ad
  property_count: 10
  slug: trygravity-ai-ad
- name: ContextualAdRequest
  property_count: 9
  slug: trygravity-ai-contextual-ad-request
- name: HealthResponse
  property_count: 2
  slug: trygravity-ai-health-response
jsonld:
- class_count: 9
  name: Trygravity Ai Context
  property_count: 34
  slug: trygravity-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at platform.trygravity.ai requiring an API key.
  name: Gravity MCP servers
  slug: gravity-mcp-servers
modified: '2026-12-24'
name: Gravity
nav: Providers
network: true
overview: 'Gravity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Ads API, Health API, and 6 more. Tagged areas include Advertising, Ad Network, Artificial Intelligence, Contextual Advertising, and Conversational AI.


  The Gravity catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gravity''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Gravity Plans Pricing
  plan_count: 2
  slug: trygravity-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Gravity Rate Limits
  slug: trygravity-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Gravity API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: trygravity-ai-rules
scopes:
- name: Gravity Scopes
  scope_count: 6
  slug: trygravity-ai-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 74.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.0
      facet: regulatory
      mean: 17.9
      score: 51.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.73
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 82.2
    developer_ergonomics: 86.0
    discoverability: 85.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 51.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gravity Authentication
  slug: trygravity-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Gravity Domain Security
  slug: trygravity-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gravity Vulnerability Disclosure
  slug: trygravity-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: request-contextual-ad
  slug: trygravity-ai-request-contextual-ad
  url: https://artifacts.apis.io/trygravity-ai/skills/trygravity-ai-request-contextual-ad.md
slug: trygravity-ai
tags:
- Advertising
- Ad Network
- Artificial Intelligence
- Contextual Advertising
- Conversational AI
- Monetization
- MCP
- Agents
website: https://www.trygravity.com/
---
