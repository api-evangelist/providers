---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Munch Studio Agentic Access
  operation_count: 20
  slug: munchstudio-com-agentic-access
  summary_line: 20 operations · 3 acting
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that lets AI assistants such as ChatGPT, Claude and Meta Muse act on a signed-in Munch Studio account: list brands, create carousels, posters and videos, preview th'
  name: Munch Studio MCP Server
  slug: munch-studio-mcp-server
- baseURL: https://mcp.munchstudio.com
  baseurl_source: declared
  description: The public Munch Studio Assistant agent (Agent2Agent protocol). Read-only, no account access.
  name: Munch Studio A2A API
  slug: munchstudio-com-a2a-api
- baseURL: https://mcp.munchstudio.com
  baseurl_source: declared
  description: Static discovery files for agents.
  name: Munch Studio Agent files API
  slug: munchstudio-com-agent-files-api
- baseURL: https://mcp.munchstudio.com
  baseurl_source: declared
  description: The Munch Studio MCP server. Requires a signed-in Munch Studio user.
  name: Munch Studio MCP API
  slug: munchstudio-com-mcp-api
- baseURL: https://mcp.munchstudio.com
  baseurl_source: declared
  description: Read-only search over public pages and published plan prices.
  name: Munch Studio Search API
  slug: munchstudio-com-search-api
artifact_total: 23
common:
- group: auth
  title: ''
  type: Security
  url: https://mcp.munchstudio.com/agent-files/developers.md
- group: auth
  href: https://artifacts.apis.io/munchstudio-com/security/munchstudio-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/munchstudio-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/munchstudio-com/agentic-access/munchstudio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/munchstudio-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/munchstudio-com/rate-limits/munchstudio-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/munchstudio-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/munchstudio-com/plans/munchstudio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/munchstudio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/rules/munchstudio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/munchstudio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/json-ld/munchstudio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/munchstudio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/munchstudio-com/vocabulary/munchstudio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/munchstudio-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/munchstudio-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/data-model/munchstudio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/munchstudio-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/conventions/munchstudio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/munchstudio-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/munchstudio-com/sandbox/munchstudio-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/munchstudio-com-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.munchstudio.com/developers
- group: design
  href: https://artifacts.apis.io/munchstudio-com/lifecycle/munchstudio-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/munchstudio-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/errors/munchstudio-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/munchstudio-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/errors/munchstudio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/munchstudio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/munchstudio-com/conformance/munchstudio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/munchstudio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/munchstudio-com/llms/munchstudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/munchstudio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/munchstudio-com/a2a/munchstudio-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/munchstudio-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/munchstudio-com/mcp/munchstudio-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/munchstudio-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/munchstudio-com/well-known/munchstudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/munchstudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/munchstudio-com/hosts/munchstudio-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/munchstudio-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/munchstudio-com/integrations/munchstudio-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/munchstudio-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/munchstudio-com/vendors/munchstudio-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/munchstudio-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.munchstudio.com/
- group: auth
  href: https://artifacts.apis.io/munchstudio-com/scopes/munchstudio-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/munchstudio-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/munchstudio-com/authentication/munchstudio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/munchstudio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/munchstudio-com/security/munchstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/munchstudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.munchstudio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.munchstudio.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.munchstudio.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.munchstudio.com/resources/step-by-step
- group: operate
  title: ''
  type: Support
  url: https://help.munchstudio.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.munchstudio.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.munchstudio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.munchstudio.com/auth?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.munchstudio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.munchstudio.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.munchstudio.com/contact
- group: company
  title: ''
  type: Partners
  url: https://www.munchstudio.com/resources/partner-with-munch
- group: other
  title: ''
  type: APICatalog
  url: https://www.munchstudio.com/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.munchstudio.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.munchstudio.com/privacy-policy
created: '2026-12-23'
description: 'Munch Studio is an AI social media manager for small businesses and agencies: it learns a business''s website, brand and voice and generates ready-to-publish posts, carousels, posters and short videos that users review, schedule and publish to Instagram, Facebook, LinkedIn, YouTube and TikTok. Multi-brand plans give agencies an isolated workspace per client. For agents it runs a remote MCP server (OAuth 2.1 with PKCE, no API keys) that acts on a signed-in user''s account with per-action approval for publishing, plus a public read-only agent search API, an NLWeb ask endpoint and a public A2A assistant.'
image: https://framerusercontent.com/images/NTAC8rany7lqRmxCIgZP8MxlrFg.png
json_schemas:
- name: A2ASendMessage
  property_count: 4
  slug: munchstudio-com-a2-asend-message
- name: JsonRpcRequest
  property_count: 4
  slug: munchstudio-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: munchstudio-com-json-rpc-response
- name: NlwebAskRequest
  property_count: 4
  slug: munchstudio-com-nlweb-ask-request
- name: SearchResponse
  property_count: 6
  slug: munchstudio-com-search-response
jsonld:
- class_count: 9
  name: Munchstudio Com Context
  property_count: 31
  slug: munchstudio-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.munchstudio.com over streamable HTTP requiring OAuth; 36 tools listed.
  name: Munch Studio MCP server
  slug: com-munchstudio-mcp
- description: ''
  name: MCP Server Card (provider-hosted)
  slug: mcp-server-card-provider-hosted
modified: '2026-12-23'
name: Munch Studio
nav: Providers
network: true
overview: 'Munch Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2A API, Agent files API, MCP API, and 2 more. Tagged areas include Agency Tools, Content Creation, Social Media, Social Media Management, and Artificial Intelligence.


  The Munch Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Munch Studio''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Munch Studio Plans Pricing
  plan_count: 5
  slug: munchstudio-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Munch Studio Rate Limits
  slug: munchstudio-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Munch Studio API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 3
  slug: munchstudio-com-rules
scopes:
- name: Munch Studio Scopes
  scope_count: 4
  slug: munchstudio-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.38
      facet: regulatory
      mean: 15.1
      score: 44.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.67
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
    contract_quality: 79.3
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Munch Studio Authentication
  slug: munchstudio-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Munch Studio Domain Security
  slug: munchstudio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Munch Studio Vulnerability Disclosure
  slug: munchstudio-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: ask-the-a2a-agent
  slug: munchstudio-com-ask-the-a2a-agent
  url: https://artifacts.apis.io/munchstudio-com/skills/munchstudio-com-ask-the-a2a-agent.md
- name: search-site-and-plan-prices
  slug: munchstudio-com-search-site-and-plan-prices
  url: https://artifacts.apis.io/munchstudio-com/skills/munchstudio-com-search-site-and-plan-prices.md
slug: munchstudio-com
tags:
- Agency Tools
- Content Creation
- Social Media
- Social Media Management
- Artificial Intelligence
- Marketing
- Video
- MCP
- A2A
website: https://www.munchstudio.com/
---
