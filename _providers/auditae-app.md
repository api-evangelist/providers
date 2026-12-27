---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: AuditAE Agentic Access
  operation_count: 21
  slug: auditae-app-agentic-access
  summary_line: 21 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://auditae.app
  baseurl_source: declared
  description: Balance, prices and top-ups.
  name: AuditAE Billing API
  slug: auditae-app-billing-api
- baseURL: https://auditae.app
  baseurl_source: declared
  description: Run prompts on answer engines and read the results.
  name: AuditAE Citations API
  slug: auditae-app-citations-api
- baseURL: https://auditae.app
  baseurl_source: declared
  description: JSON-LD generation, validation and Wikidata lookups.
  name: AuditAE Schema API
  slug: auditae-app-schema-api
- baseURL: https://auditae.app
  baseurl_source: declared
  description: Page checks and site crawls.
  name: AuditAE Technical API
  slug: auditae-app-technical-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/auditae-app/capabilities/auditae-app-capability-edges.yml
  title: AuditAE Business Capability Map
  type: CapabilityMap
  url: capabilities/auditae-app-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/auditae-app/well-known/auditae-app-wordpress-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auditae-app-wordpress-security.txt
- group: agent
  href: https://artifacts.apis.io/auditae-app/agentic-access/auditae-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auditae-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/auditae-app/rate-limits/auditae-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/auditae-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/auditae-app/plans/auditae-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auditae-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/auditae-app/rules/auditae-app-rules.yml
  title: ''
  type: Spectral
  url: rules/auditae-app-rules.yml
- group: design
  href: https://artifacts.apis.io/auditae-app/json-ld/auditae-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auditae-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/auditae-app/vocabulary/auditae-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auditae-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/auditae-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/auditae-app/data-model/auditae-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auditae-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/auditae-app/authentication/auditae-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auditae-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/auditae-app/errors/auditae-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auditae-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auditae-app/conformance/auditae-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auditae-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/auditae-app/llms/auditae-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditae-app-llms.txt
- group: build
  href: https://artifacts.apis.io/auditae-app/mcp/auditae-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/auditae-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/auditae-app/mcp/auditae-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/auditae-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/auditae-app/well-known/auditae-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auditae-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/auditae-app/hosts/auditae-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auditae-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/auditae-app/vendors/auditae-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auditae-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://auditae.app/sign-up?redirect_url=%2Fdashboard%2Foverview%3Fsrc%3Dheader&src=header
- group: start
  title: ''
  type: GettingStarted
  url: https://auditae.app/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/auditae-app/security/auditae-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditae-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auditae.app/
- group: docs
  title: ''
  type: Documentation
  url: https://auditae.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://auditae.app/api
- group: commercial
  title: ''
  type: Pricing
  url: https://auditae.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://auditae.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auditae.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditae.app/privacy
- group: commercial
  href: https://artifacts.apis.io/auditae-app/terms/auditae-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auditae-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auditae-app/privacy/auditae-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditae-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auditae-app/eligibility/auditae-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auditae-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auditae-app/ai-preferences/auditae-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auditae-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/auditae-app/data-license/auditae-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auditae-app-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://auditae.app/openapi.json
  - status: 401
    url: https://auditae.app/api/mcp
  - status: 401
    url: https://auditae.app/api/graphql
  - status: 200
    url: https://auditae.app/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: AuditAE provides AI visibility tracking software that monitors whether large language model responses such as ChatGPT, Perplexity, Gemini, and Google AI Overviews cite your brand when users ask questions related to your product category. The platform offers automated checks, highlights gaps, and suggests precise edits to improve AI search citation, with pricing starting at $5 free and per‑check costs as low as 5–12¢.
finops:
- has_sources: true
  method: derived
  name: AuditAE Finops
  primary_unit: ''
  service_category: ''
  slug: auditae-app-finops
  template: true
image: https://auditae.app/opengraph-image?2b4c3c69e9f271c7
json_schemas:
- name: Audit
  property_count: 15
  slug: auditae-app-audit
- name: BillingState
  property_count: 8
  slug: auditae-app-billing-state
- name: CrawlCheckDetail
  property_count: 14
  slug: auditae-app-crawl-check-detail
- name: CrawlCheck
  property_count: 15
  slug: auditae-app-crawl-check
- name: CrawlComparison
  property_count: 15
  slug: auditae-app-crawl-comparison
- name: CrawlResult
  property_count: 36
  slug: auditae-app-crawl-result
- name: CrawlSettings
  property_count: 13
  slug: auditae-app-crawl-settings
- name: DiscoveredEntity
  property_count: 14
  slug: auditae-app-discovered-entity
- name: Engine
  property_count: 0
  slug: auditae-app-engine
- name: QueuedAudit
  property_count: 3
  slug: auditae-app-queued-audit
- name: RunResult
  property_count: 9
  slug: auditae-app-run-result
- name: TopUpCheckout
  property_count: 4
  slug: auditae-app-top-up-checkout
- name: TopUpPaid
  property_count: 5
  slug: auditae-app-top-up-paid
jsonld:
- class_count: 38
  name: Auditae App Context
  property_count: 236
  slug: auditae-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at auditae.app.
  name: AuditAE MCP Server
  slug: auditae-app-mcp-yml
modified: '2026-11-02'
name: AuditAE
nav: Providers
network: true
overview: 'AuditAE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Citations API, Schema API, and 1 more. Tagged areas include Artificial Intelligence, SEO, Marketing, Software-as-a-Service, and Visibility.


  The AuditAE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AuditAE''s developer surface includes authentication, signup flow, getting-started guide, documentation, API reference, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: AuditAE Plans Pricing
  plan_count: 1
  slug: auditae-app-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: AuditAE Rate Limits
  slug: auditae-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: AuditAE API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 7
  slug: auditae-app-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.99
  coverage:
    artifact_dirs: 42
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/auditae-app/auditae-app-2026-12-08T193247.png
security:
- kind: authentication
  name: AuditAE Authentication
  slug: auditae-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AuditAE Domain Security
  slug: auditae-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: check-citation
  slug: check-citation
  url: https://artifacts.apis.io/auditae-app/skills/check-citation.md
slug: auditae-app
tags:
- Artificial Intelligence
- SEO
- Marketing
- Software-as-a-Service
- Visibility
website: https://auditae.app/
---
