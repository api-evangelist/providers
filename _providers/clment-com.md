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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Clment Agentic Access
  operation_count: 57
  slug: clment-com-agentic-access
  summary_line: 57 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: The people in your organization you can tag or assign work to, and your own inbox.
  name: Clment Collaborators API
  slug: clment-com-collaborators-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Upload, read, update, and delete contracts.
  name: Clment Contracts API
  slug: clment-com-contracts-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Standalone document conversion utilities (not tied to a contract). PDF-to-Word conversion is high-fidelity — layout, tables, and styles are preserved.
  name: Clment Conversion API
  slug: clment-com-conversion-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Portfolio-level numbers behind the Insights dashboard.
  name: Clment Insights API
  slug: clment-com-insights-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Poll the status of long-running upload / review / redline jobs.
  name: Clment Jobs API
  slug: clment-com-jobs-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Renewal, expiry, and custom dates extracted or added.
  name: Clment Key dates API
  slug: clment-com-key-dates-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: AI review artifacts — findings, verdicts, risk.
  name: Clment Reviews API
  slug: clment-com-reviews-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: The rulebooks AI reviews evaluate contracts against (sometimes known as playbooks).
  name: Clment Rulebooks API
  slug: clment-com-rulebooks-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Natural-language and filtered search across contracts.
  name: Clment Search API
  slug: clment-com-search-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: The contract-type classification tree.
  name: Clment Taxonomy API
  slug: clment-com-taxonomy-api
- baseURL: https://api-us.clment.com/v1
  baseurl_source: declared
  description: Credits, limits, and where the billing period stands.
  name: Clment Usage API
  slug: clment-com-usage-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/clment-com/capabilities/clment-com-capability-edges.yml
  title: Clment Business Capability Map
  type: CapabilityMap
  url: capabilities/clment-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clment-com/agentic-access/clment-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clment-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clment-com/rate-limits/clment-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clment-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clment-com/plans/clment-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clment-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clment-com/rules/clment-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clment-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clment-com/json-ld/clment-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clment-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clment-com/vocabulary/clment-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clment-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clment-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clment-com/data-model/clment-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clment-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/clment-com/conventions/clment-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clment-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clment-com/scopes/clment-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clment-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clment-com/lifecycle/clment-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clment-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clment-com/lifecycle/clment-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clment-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clment-com/errors/clment-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clment-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clment-com/errors/clment-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clment-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clment-com/conformance/clment-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clment-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/clment-com/overlays/clment-com-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clment-com-rest-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clment-com/llms/clment-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clment-com-llms.txt
- group: build
  href: https://artifacts.apis.io/clment-com/mcp/clment-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clment-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clment-com/mcp/clment-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clment-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clment-com/well-known/clment-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clment-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clment-com/hosts/clment-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clment-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clment-com/integrations/clment-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clment-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clment-com/vendors/clment-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clment-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/clment-com/packages/clment-com-packages.yml
  title: ''
  type: Packages
  url: packages/clment-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/clment-com/authentication/clment-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clment-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clment-com/security/clment-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clment-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clment.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clment.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://clment.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://clment.com/help/api
- group: start
  title: ''
  type: GettingStarted
  url: https://clment.com/help/api-authentication
- group: operate
  title: ''
  type: Support
  url: https://clment.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://clment.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clment.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clment.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://clment.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://clment.com/status
- group: design
  title: ''
  type: Webhooks
  url: https://clment.com/help/webhook-events-catalog
- group: company
  title: ''
  type: About
  url: https://clment.com/about
- group: build
  title: ''
  type: Integrations
  url: https://clment.com/integrations
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://clment.com/dpa
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@clment/sdk
- group: start
  title: ''
  type: SignUp
  url: https://app.clment.com/register
- group: commercial
  href: https://artifacts.apis.io/clment-com/terms/clment-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clment-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clment-com/privacy/clment-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clment-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/clment-com/data-license/clment-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clment-com-data-license.yml
created: '2026-11-04'
description: Clment is an AI contract-review product built by Contract Eagle Limited, a New Zealand contract-management software company. It checks incoming PDF or Word contracts against a customer's own rulebook (or a default one), quotes the exact clause behind every risk, tracks key dates and obligations, and marks suggested fixes as redlines into a Word document ready to send back. Clment publishes a REST API with an API reference, webhooks event catalog, an MCP server with a skills catalog, and a TypeScript SDK (@clment/sdk) on npm. Plans include a free tier.
image: https://clment.com/og-image.png
json_schemas:
- name: ChatSession
  property_count: 7
  slug: clment-com-chat-session
- name: ChatSessionSummary
  property_count: 7
  slug: clment-com-chat-session-summary
- name: Contract
  property_count: 29
  slug: clment-com-contract
- name: DocumentVersion
  property_count: 12
  slug: clment-com-document-version
- name: Finding
  property_count: 13
  slug: clment-com-finding
- name: Insights
  property_count: 5
  slug: clment-com-insights
- name: JobStatus
  property_count: 0
  slug: clment-com-job-status
- name: KeyDate
  property_count: 22
  slug: clment-com-key-date
- name: Mention
  property_count: 14
  slug: clment-com-mention
- name: OrgSummary
  property_count: 3
  slug: clment-com-org-summary
- name: Rulebook
  property_count: 9
  slug: clment-com-rulebook
- name: RulebookStatus
  property_count: 0
  slug: clment-com-rulebook-status
- name: UploadResult
  property_count: 1
  slug: clment-com-upload-result
- name: UsageSummary
  property_count: 4
  slug: clment-com-usage-summary
jsonld:
- class_count: 27
  name: Clment Com Context
  property_count: 125
  slug: clment-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api-us.clment.com over streamable HTTP requiring OAuth; 37 tools listed.
  name: Clment MCP server
  slug: com-clment-clment
modified: '2026-11-04'
name: Clment
nav: Providers
network: true
overview: 'Clment publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Collaborators API, Contracts API, Conversion API, and 8 more. Tagged areas include Company, Contract Review, Legal Tech, Artificial Intelligence, and Contract Management.


  The Clment catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clment''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Clment Plans Pricing
  plan_count: 4
  slug: clment-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Clment Rate Limits
  slug: clment-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Clment API Rules
  rule_count: 70
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 10
  slug: clment-com-rules
scopes:
- name: Clment Scopes
  scope_count: 2
  slug: clment-com-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 15.1
      score: 31.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.16
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 65.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clment Authentication
  slug: clment-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Clment Domain Security
  slug: clment-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: answer-portfolio-questions
  slug: clment-com-answer-portfolio-questions
  url: https://artifacts.apis.io/clment-com/skills/clment-com-answer-portfolio-questions.md
- name: convert-pdf-to-word
  slug: clment-com-convert-pdf-to-word
  url: https://artifacts.apis.io/clment-com/skills/clment-com-convert-pdf-to-word.md
- name: review-a-contract
  slug: clment-com-review-a-contract
  url: https://artifacts.apis.io/clment-com/skills/clment-com-review-a-contract.md
- name: track-key-dates
  slug: clment-com-track-key-dates
  url: https://artifacts.apis.io/clment-com/skills/clment-com-track-key-dates.md
- name: triage-review-workload
  slug: clment-com-triage-review-workload
  url: https://artifacts.apis.io/clment-com/skills/clment-com-triage-review-workload.md
slug: clment-com
tags:
- Company
- Contract Review
- Legal Tech
- Artificial Intelligence
- Contract Management
- Redlining
- MCP
- REST API
website: https://clment.com/
---
