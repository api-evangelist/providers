---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ChimpanSEO Agentic Access
  operation_count: 4
  slug: chimpanseo-app-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://chimpanseo.app
  baseurl_source: declared
  description: Free public GEO audit
  name: ChimpanSEO Audit API
  slug: chimpanseo-app-audit-api
- baseURL: https://chimpanseo.app
  baseurl_source: declared
  description: Model Context Protocol endpoint
  name: ChimpanSEO MCP API
  slug: chimpanseo-app-mcp-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/chimpanseo-app/capabilities/chimpanseo-app-capability-edges.yml
  title: ChimpanSEO Business Capability Map
  type: CapabilityMap
  url: capabilities/chimpanseo-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chimpanseo-app/agentic-access/chimpanseo-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chimpanseo-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chimpanseo-app/rate-limits/chimpanseo-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chimpanseo-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chimpanseo-app/plans/chimpanseo-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chimpanseo-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/rules/chimpanseo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/chimpanseo-app-rules.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/json-ld/chimpanseo-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chimpanseo-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/vocabulary/chimpanseo-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chimpanseo-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chimpanseo-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/data-model/chimpanseo-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chimpanseo-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/conventions/chimpanseo-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chimpanseo-app-conventions.yml
- group: operate
  href: https://artifacts.apis.io/chimpanseo-app/lifecycle/chimpanseo-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chimpanseo-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/lifecycle/chimpanseo-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chimpanseo-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/errors/chimpanseo-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chimpanseo-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chimpanseo-app/conformance/chimpanseo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chimpanseo-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/chimpanseo-app/overlays/chimpanseo-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chimpanseo-app-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chimpanseo-app/llms/chimpanseo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chimpanseo-app-llms.txt
- group: build
  href: https://artifacts.apis.io/chimpanseo-app/mcp/chimpanseo-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chimpanseo-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chimpanseo-app/mcp/chimpanseo-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chimpanseo-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chimpanseo-app/well-known/chimpanseo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chimpanseo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/chimpanseo-app/hosts/chimpanseo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chimpanseo-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/chimpanseo-app/integrations/chimpanseo-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chimpanseo-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chimpanseo-app/vendors/chimpanseo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chimpanseo-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://chimpanseo.app/blog/what-should-the-minimum-viable-geo-setup-contain-it
- group: docs
  title: ''
  type: APIReference
  url: https://chimpanseo.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/chimpanseo-app/authentication/chimpanseo-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chimpanseo-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chimpanseo-app/security/chimpanseo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chimpanseo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chimpanseo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://chimpanseo.app/docs
- group: company
  title: ''
  type: Blog
  url: https://chimpanseo.app/blog
- group: operate
  title: ''
  type: Support
  url: https://chimpanseo.app/contact
- group: start
  title: ''
  type: SignUp
  url: https://chimpanseo.app/signup
- group: start
  title: ''
  type: Login
  url: https://chimpanseo.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chimpanseo.app/legal/termini
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chimpanseo.app/legal/privacy
- group: company
  title: ''
  type: About
  url: https://chimpanseo.app/about
- group: commercial
  href: https://artifacts.apis.io/chimpanseo-app/terms/chimpanseo-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chimpanseo-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chimpanseo-app/privacy/chimpanseo-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chimpanseo-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chimpanseo-app/eligibility/chimpanseo-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chimpanseo-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chimpanseo-app/ai-preferences/chimpanseo-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chimpanseo-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chimpanseo-app/data-license/chimpanseo-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chimpanseo-app-data-license.yml
created: '2026-11-03'
description: ChimpanSEO is a GEO (generative engine optimization) and AI SEO software service, built and operated independently in Italy, that writes articles structured for extraction and citation by AI answer engines such as ChatGPT, Perplexity and Google AI Overviews, based on 9 optimization methods from academic GEO research (KDD 2024). It connects to WordPress sites to publish drafts or live posts, schedules them on an editorial calendar, scores each article for AEO quality, offers a free SEO audit, and exposes a remote MCP server (Streamable HTTP, Bearer API key) so AI agents like Claude Code and Cursor can run the same workflow. Plans start from EUR 19/month with a 15-day free trial.
image: https://chimpanseo.app/opengraph-image.png?opengraph-image.10_82t~p~9pdi.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: chimpanseo-app-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: chimpanseo-app-json-rpc-response
jsonld:
- class_count: 3
  name: Chimpanseo App Context
  property_count: 13
  slug: chimpanseo-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at chimpanseo.app requiring an API key; 13 tools listed.
  name: ChimpanSEO MCP Server
  slug: chimpanseo-mcp-server
modified: '2026-11-03'
name: ChimpanSEO
nav: Providers
network: true
overview: 'ChimpanSEO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Audit API and MCP API. Tagged areas include Company, SEO, Generative Engine Optimization, AI Content, and Content Marketing.


  The ChimpanSEO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChimpanSEO''s developer surface includes getting-started guide, API reference, authentication, documentation, engineering blog, support, signup flow, and 33 more developer resources.'
plans:
- name: ChimpanSEO Plans Pricing
  plan_count: 4
  slug: chimpanseo-app-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: ChimpanSEO Rate Limits
  slug: chimpanseo-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ChimpanSEO API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: chimpanseo-app-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.29
  coverage:
    artifact_dirs: 36
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chimpanseo-app/chimpanseo-app-2026-12-08T195932.png
security:
- kind: authentication
  name: ChimpanSEO Authentication
  slug: chimpanseo-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ChimpanSEO Domain Security
  slug: chimpanseo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: chimpanseo-free-geo-audit
  slug: chimpanseo-app-free-geo-audit
  url: https://artifacts.apis.io/chimpanseo-app/skills/chimpanseo-app-free-geo-audit.md
- name: chimpanseo-generate-and-publish-article
  slug: chimpanseo-app-generate-and-publish-article
  url: https://artifacts.apis.io/chimpanseo-app/skills/chimpanseo-app-generate-and-publish-article.md
slug: chimpanseo-app
tags:
- Company
- SEO
- Generative Engine Optimization
- AI Content
- Content Marketing
- WordPress
- MCP
website: https://chimpanseo.app/
---
