---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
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
  trial: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: BillyBot Agentic Access
  operation_count: 3
  slug: billybot-ai-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets ChatGPT, Grok and other compatible assistants use Billy's flooring tools and, with an eligible office owner's OAuth consent, look up business records, pri
  name: BillyBot MCP Server
  slug: mcp-server
- description: Unauthenticated JSON endpoints and a no-sign-in MCP server for finding UK flooring businesses that use BillyBot and chose to be listed, by postcode area and flooring type, getting a guide price on the
  name: BillyBot Public Flooring Business Directory
  slug: public-business-directory
- baseURL: https://app.billybot.ai
  baseurl_source: declared
  description: The Authentication API from BillyBot, for authentication.
  name: BillyBot Authentication API
  slug: billybot-ai-authentication-api
- baseURL: https://app.billybot.ai
  baseurl_source: declared
  description: The Cutting plans API from BillyBot, for cutting plans.
  name: BillyBot Cutting plans API
  slug: billybot-ai-cutting-plans-api
- baseURL: https://app.billybot.ai
  baseurl_source: declared
  description: The Editor API from BillyBot, for editor.
  name: BillyBot Editor API
  slug: billybot-ai-editor-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/billybot-ai/agentic-access/billybot-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/billybot-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/billybot-ai/rate-limits/billybot-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/billybot-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/billybot-ai/plans/billybot-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billybot-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/rules/billybot-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/billybot-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/json-ld/billybot-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billybot-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/billybot-ai/vocabulary/billybot-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billybot-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/billybot-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/data-model/billybot-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billybot-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/components/billybot-ai-components.yml
  title: ''
  type: Components
  url: components/billybot-ai-components.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/conventions/billybot-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/billybot-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/billybot-ai/sandbox/billybot-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/billybot-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/billybot-ai/scopes/billybot-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/billybot-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://app.billybot.ai/developers
- group: design
  href: https://artifacts.apis.io/billybot-ai/lifecycle/billybot-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/billybot-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/errors/billybot-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/billybot-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/billybot-ai/conformance/billybot-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billybot-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/billybot-ai/llms/billybot-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billybot-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/billybot-ai/llms/billybot-ai-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billybot-ai-site-llms.txt
- group: build
  href: https://artifacts.apis.io/billybot-ai/mcp/billybot-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/billybot-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/billybot-ai/well-known/billybot-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/billybot-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/billybot-ai/hosts/billybot-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/billybot-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/billybot-ai/integrations/billybot-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/billybot-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/billybot-ai/vendors/billybot-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/billybot-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/billybot-ai/authentication/billybot-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billybot-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/billybot-ai/security/billybot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billybot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billybot.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.billybot.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://billybot.ai/ai-assistants/
- group: docs
  title: ''
  type: APIReference
  url: https://app.billybot.ai/api/embed/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://billybot.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.billybot.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.billybot.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.billybot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.billybot.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://billybot.ai/resources/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Profitfloorcoverings-wq/BillyBot
- group: other
  title: ''
  type: Subprocessors
  url: https://app.billybot.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.billybot.ai/privacy
created: '2026-12-24'
description: BillyBot (BillyBot Ltd, Yeovil, UK) is an AI operator built for UK flooring businesses and contractors. It runs the office side of a flooring firm, from enquiry emails and quoting on the business's own supplier prices, through estimating from drawings, carpet and LVT cutting plans, diary and fitter scheduling and RAMS, to invoicing into Xero, Sage or QuickBooks. Developers can call the Floor Plan API (room measurements in, cutting plan out) with an OpenAPI 3.1 reference, AI assistants can connect to an OAuth-protected remote MCP server, and a public MCP server and JSON endpoints expose flooring businesses that chose to be listed.
image: https://billybot.ai/images/og-image.png
json_schemas:
- name: CuttingPlanRequest
  property_count: 6
  slug: billybot-ai-cutting-plan-request
- name: CuttingPlanResponse
  property_count: 7
  slug: billybot-ai-cutting-plan-response
- name: Plan
  property_count: 1
  slug: billybot-ai-plan
- name: Specification
  property_count: 4
  slug: billybot-ai-specification
- name: TokenRequest
  property_count: 3
  slug: billybot-ai-token-request
- name: TokenResponse
  property_count: 3
  slug: billybot-ai-token-response
jsonld:
- class_count: 11
  name: Billybot Ai Context
  property_count: 64
  slug: billybot-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.billybot.ai over streamable HTTP requiring OAuth; 2 tools listed.
  name: io.github.Profitfloorcoverings-wq/billybot-flooring
  slug: io-github-profitfloorcoverings-wq-billybot-flooring
- description: ''
  name: Public MCP endpoint
  slug: public-mcp-endpoint
modified: '2026-12-24'
name: BillyBot
nav: Providers
network: true
overview: 'BillyBot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Cutting plans API, Editor API, and 2 more. Tagged areas include Company, Flooring, Construction, Quoting, and Estimating.


  The BillyBot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BillyBot''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, engineering blog, and 31 more developer resources.'
plans:
- name: BillyBot Plans Pricing
  plan_count: 6
  slug: billybot-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: BillyBot Rate Limits
  slug: billybot-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: BillyBot API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: billybot-ai-rules
scopes:
- name: BillyBot Scopes
  scope_count: 7
  slug: billybot-ai-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BillyBot Authentication
  slug: billybot-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: BillyBot Domain Security
  slug: billybot-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: embed-floor-plan-editor
  slug: billybot-ai-embed-floor-plan-editor
  url: https://artifacts.apis.io/billybot-ai/skills/billybot-ai-embed-floor-plan-editor.md
- name: generate-cutting-plan
  slug: billybot-ai-generate-cutting-plan
  url: https://artifacts.apis.io/billybot-ai/skills/billybot-ai-generate-cutting-plan.md
slug: billybot-ai
tags:
- Company
- Flooring
- Construction
- Quoting
- Estimating
- Invoicing
- Artificial Intelligence
- MCP
- Small Business
- United Kingdom
website: https://billybot.ai/
---
