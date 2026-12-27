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
  - sandbox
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
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Contrie Agentic Access
  operation_count: 16
  slug: contrie-com-agentic-access
  summary_line: 16 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Account API from Contrie — 1 operation(s) for account.
  name: Contrie Account API
  slug: contrie-com-account-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Evidence API from Contrie — 2 operation(s) for evidence.
  name: Contrie Evidence API
  slug: contrie-com-evidence-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Extract API from Contrie — 1 operation(s) for extract.
  name: Contrie Extract API
  slug: contrie-com-extract-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Contrie — 1 operation(s) for health.
  name: Contrie Health API
  slug: contrie-com-health-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Mcp API from Contrie — 1 operation(s) for mcp.
  name: Contrie MCP API
  slug: contrie-com-mcp-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Monitors API from Contrie — 2 operation(s) for monitors.
  name: Contrie Monitors API
  slug: contrie-com-monitors-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Scrape API from Contrie — 1 operation(s) for scrape.
  name: Contrie Scrape API
  slug: contrie-com-scrape-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Search API from Contrie — 1 operation(s) for search.
  name: Contrie Search API
  slug: contrie-com-search-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Verification API from Contrie — 2 operation(s) for verification.
  name: Contrie Verification API
  slug: contrie-com-verification-api
- baseURL: https://www.contrie.com
  baseurl_source: declared
  description: The Verify API from Contrie — 1 operation(s) for verify.
  name: Contrie Verify API
  slug: contrie-com-verify-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/contrie-com/capabilities/contrie-com-capability-edges.yml
  title: Contrie Business Capability Map
  type: CapabilityMap
  url: capabilities/contrie-com-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://www.contrie.com/mcp
- group: agent
  href: https://artifacts.apis.io/contrie-com/agentic-access/contrie-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contrie-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/contrie-com/rate-limits/contrie-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contrie-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contrie-com/plans/contrie-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contrie-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/rules/contrie-com-rules.yml
  title: ''
  type: Spectral
  url: rules/contrie-com-rules.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/json-ld/contrie-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contrie-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/contrie-com/vocabulary/contrie-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contrie-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/contrie-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/data-model/contrie-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contrie-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/conventions/contrie-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/contrie-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/conventions/contrie-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contrie-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/contrie-com/sandbox/contrie-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/contrie-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/contrie-com/security/contrie-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/contrie-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contrie-com/scopes/contrie-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contrie-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/contrie-com/lifecycle/contrie-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/contrie-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/lifecycle/contrie-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contrie-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/errors/contrie-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contrie-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contrie-com/conformance/contrie-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contrie-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/contrie-com/overlays/contrie-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contrie-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/contrie-com/llms/contrie-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contrie-com-llms.txt
- group: build
  href: https://artifacts.apis.io/contrie-com/mcp/contrie-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/contrie-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/contrie-com/well-known/contrie-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contrie-com-security.txt
- group: auth
  href: https://artifacts.apis.io/contrie-com/well-known/contrie-com-contrie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contrie-com-contrie-security.txt
- group: agent
  href: https://artifacts.apis.io/contrie-com/well-known/contrie-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contrie-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/contrie-com/hosts/contrie-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contrie-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/contrie-com/integrations/contrie-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/contrie-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contrie-com/vendors/contrie-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contrie-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/contrie-com/packages/contrie-com-packages.yml
  title: ''
  type: SDKs
  url: packages/contrie-com-packages.yml
- group: build
  href: https://artifacts.apis.io/contrie-com/packages/contrie-com-packages.yml
  title: ''
  type: Packages
  url: packages/contrie-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/contrie-com/authentication/contrie-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contrie-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contrie-com/security/contrie-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contrie-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contrie-com/security/contrie-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contrie-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.contrie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.contrie.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contrie.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.contrie.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.contrie.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contrie.com/privacy
- group: commercial
  href: https://artifacts.apis.io/contrie-com/terms/contrie-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contrie-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contrie-com/privacy/contrie-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contrie-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contrie-com/eligibility/contrie-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contrie-com-eligibility.yml
created: '2026-11-04'
description: 'Contrie (contrie.com) is web data infrastructure for AI agents: send a URL plus a description or a supported JSON Schema and it returns structured data or readable markdown from one public page or supplied HTML, with an acceptance decision, source evidence, text-support (grounding) checks, a stage trace and per-request customer credits. It is offered as a hosted MCP server, a REST API with a published OpenAPI document, and an llms.txt index for agents, with idempotent retries and free refusals for structured output that fails its quality gate.'
image: https://www.contrie.com/opengraph-image?aa1b7715b47de08f
json_schemas:
- name: CustomerAccountStatus
  property_count: 6
  slug: contrie-com-customer-account-status
- name: ExtractionResponse
  property_count: 5
  slug: contrie-com-extraction-response
- name: MonitorEvent
  property_count: 7
  slug: contrie-com-monitor-event
- name: ScrapeRequest
  property_count: 6
  slug: contrie-com-scrape-request
- name: SearchResponse
  property_count: 3
  slug: contrie-com-search-response
- name: SnapshotVerificationRequest
  property_count: 3
  slug: contrie-com-snapshot-verification-request
- name: VerifyResponse
  property_count: 6
  slug: contrie-com-verify-response
jsonld:
- class_count: 24
  name: Contrie Com Context
  property_count: 79
  slug: contrie-com-context
layout: provider
mcp_servers:
- description: ''
  name: Contrie MCP Server
  slug: mcp
modified: '2026-11-04'
name: Contrie
nav: Providers
network: true
overview: 'Contrie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Evidence API, Extract API, and 7 more. Tagged areas include Company, Web Scraping, Data Extraction, AI Agents, and MCP.


  The Contrie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contrie''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Contrie Plans Pricing
  plan_count: 3
  slug: contrie-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 8
  name: Contrie Rate Limits
  slug: contrie-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Contrie API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 4
  slug: contrie-com-rules
scopes:
- name: Contrie Scopes
  scope_count: 2
  slug: contrie-com-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.56
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Contrie Authentication
  slug: contrie-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Contrie Domain Security
  slug: contrie-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Contrie Vulnerability Disclosure
  slug: contrie-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: contrie-web-extract
  slug: contrie-com-contrie-web-extract
  url: https://artifacts.apis.io/contrie-com/skills/contrie-com-contrie-web-extract.md
- name: extract-structured-data-from-a-page
  slug: contrie-com-extract-structured-data-from-a-page
  url: https://artifacts.apis.io/contrie-com/skills/contrie-com-extract-structured-data-from-a-page.md
- name: monitor-a-page-for-changes
  slug: contrie-com-monitor-a-page-for-changes
  url: https://artifacts.apis.io/contrie-com/skills/contrie-com-monitor-a-page-for-changes.md
- name: read-a-page-as-markdown
  slug: contrie-com-read-a-page-as-markdown
  url: https://artifacts.apis.io/contrie-com/skills/contrie-com-read-a-page-as-markdown.md
- name: search-the-curated-index
  slug: contrie-com-search-the-curated-index
  url: https://artifacts.apis.io/contrie-com/skills/contrie-com-search-the-curated-index.md
- name: verify-an-evidence-packet
  slug: contrie-com-verify-an-evidence-packet
  url: https://artifacts.apis.io/contrie-com/skills/contrie-com-verify-an-evidence-packet.md
slug: contrie-com
tags:
- Company
- Web Scraping
- Data Extraction
- AI Agents
- MCP
- Structured Data
- Markdown
website: https://www.contrie.com/
---
