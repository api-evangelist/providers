---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: audit.domains Agentic Access
  operation_count: 49
  slug: audit-domains-agentic-access
  summary_line: 49 operations
api_count: 5
apis:
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Reports the plan, monthly API allowance, balance and usage of the calling key without spending a call.
  name: audit.domains Account API
  slug: audit-domains-account-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Deterministic valuation of one domain with a low and high interval, factor scores and comparable sales. Supports dry runs and safe retries with an Idempotency-Key header.
  name: audit.domains Appraisals API
  slug: audit-domains-appraisals-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Appraises several domains in one call, or runs a portfolio as a batch job that can be polled, resumed and cancelled while chunks are pending.
  name: audit.domains Bulk API
  slug: audit-domains-bulk-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Searches recorded domain sales in the curated verified corpus by keyword, extension, price, year and venue, with page-based pagination.
  name: audit.domains Sales API
  slug: audit-domains-sales-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: 'Pay-per-call domain reports for software without an API key: a low-cost stored-figure check, buyer due diligence, dislocation, portfolio audit, deal radar, defensive pack, email audit, brand protectio'
  name: audit.domains Domain Reports API
  slug: audit-domains-domains-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Lists domains approaching expiry and domains that have recently expired, with cursor pagination, so buyers and agents can watch the drop market.
  name: audit.domains Expiring Domains API
  slug: audit-domains-expiring-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Free research over a dated snapshot of public federal award records, and validation of a provider manifest.
  name: audit.domains Government Awards API
  slug: audit-domains-awards-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Lists what the government award research lane offers and whether each part is open.
  name: audit.domains Government Catalog API
  slug: audit-domains-catalog-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Terms and purchase of paid government award research packets, settled over x402.
  name: audit.domains Government Award Packets API
  slug: audit-domains-packets-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: A prepaid balance held by a wallet address, signed in with Sign-In-With-X, for the government award research lane.
  name: audit.domains Government Wallet API
  slug: audit-domains-wallet-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: Watches domain names for material changes in registry state, recorded sales or stored figures. Watches can be created or upserted, events are collected for a fee, and a signed doorbell webhook announc
  name: audit.domains Watch API
  slug: audit-domains-watch-api
- baseURL: https://audit.domains
  baseurl_source: declared
  description: A polled HTTP feed of changed marketplace listings, with a cursor and event ids for deduplication.
  name: audit.domains Marketplace Change Feed
  slug: audit-domains-market-events-api
- baseURL: https://audit.domains
  baseurl_source: declared
  conformant_ops: 0
  description: The machine API from audit.domains, for machine.
  name: audit.domains Machine API
  slug: audit-domains-machine-api
artifact_total: 49
asyncapis:
- description: HTTP polling from the consumer perspective. The first request covers the previous 24 hours. Keep the last cursor and deduplicate events by id. This is a view of changed rows, not a complete history or
  name: audit.domains marketplace change feed
  slug: audit-domains-market-events-asyncapi
common:
- group: operate
  href: https://artifacts.apis.io/audit-domains/rate-limits/audit-domains-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/audit-domains-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/audit-domains/cli/audit-domains-cli.yml
  title: ''
  type: CLI
  url: cli/audit-domains-cli.yml
- group: operate
  href: https://artifacts.apis.io/audit-domains/changelog/audit-domains-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/audit-domains-changelog.yml
- group: start
  href: https://artifacts.apis.io/audit-domains/sandbox/audit-domains-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/audit-domains-sandbox.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/lifecycle/audit-domains-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/audit-domains-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/audit-domains/packages/audit-domains-packages.yml
  title: ''
  type: SDKs
  url: packages/audit-domains-packages.yml
- group: build
  href: https://artifacts.apis.io/audit-domains/packages/audit-domains-packages.yml
  title: ''
  type: Packages
  url: packages/audit-domains-packages.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/rules/audit-domains-provider-rules.json
  title: Provider-published copy (first-party)
  type: Spectral
  url: rules/audit-domains-provider-rules.json
- group: design
  href: https://artifacts.apis.io/audit-domains/conformance/audit-domains-provider-conformance.json
  title: Provider-published copy (first-party)
  type: Conformance
  url: conformance/audit-domains-provider-conformance.json
- group: design
  href: https://artifacts.apis.io/audit-domains/vocabulary/audit-domains-provider-vocabulary.json
  title: Provider-published copy (first-party)
  type: Vocabulary
  url: vocabulary/audit-domains-provider-vocabulary.json
- group: other
  href: https://artifacts.apis.io/audit-domains/overlays/audit-domains-provider-overlay.json
  title: Provider-published copy (first-party)
  type: Overlay
  url: overlays/audit-domains-provider-overlay.json
- group: build
  title: ''
  type: SDK
  url: https://audit.domains/api/audit-domains.mjs
- group: build
  title: ''
  type: SDK
  url: https://audit.domains/api/audit_domains.py
- group: build
  title: ''
  type: SDK
  url: https://audit.domains/api/audit_domains.rb
- group: docs
  title: ''
  type: AsyncAPI
  url: https://audit.domains/api/market-events.json
- group: build
  title: ''
  type: CLI
  url: https://audit.domains/api/audit-domains.mjs
- group: build
  title: ''
  type: Postman
  url: https://audit.domains/api/postman.json
- group: agent
  href: https://artifacts.apis.io/audit-domains/agentic-access/audit-domains-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audit-domains-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/audit-domains/plans/audit-domains-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audit-domains-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://audit.domains/api/rate-limits.json
- group: commercial
  title: ''
  type: FinOps
  url: https://audit.domains/api/finops.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://audit.domains/api/changes.md
- group: design
  title: ''
  type: Spectral
  url: https://audit.domains/api/spectral.json
- group: design
  href: https://artifacts.apis.io/audit-domains/conformance/audit-domains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audit-domains-conformance.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/vocabulary/audit-domains-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audit-domains-vocabulary.yml
- group: other
  title: ''
  type: Overlay
  url: https://audit.domains/api/read-only.overlay.json
- group: auth
  title: ''
  type: Scopes
  url: https://audit.domains/api/scopes.json
- group: design
  title: ''
  type: Webhooks
  url: https://audit.domains/api/openapi-watch.json
- group: start
  title: ''
  type: GettingStarted
  url: https://audit.domains/.well-known/api-onboarding
- group: start
  title: ''
  type: APIOnboarding
  url: https://audit.domains/.well-known/api-onboarding
- group: start
  title: ''
  type: Quickstart
  url: https://audit.domains/api/quickstarts/index.md
- group: auth
  href: https://artifacts.apis.io/audit-domains/authentication/audit-domains-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audit-domains-authentication.yml
- group: operate
  title: ''
  type: SLA
  url: https://audit.domains/api/sla.md
- group: operate
  title: ''
  type: Deprecation
  url: https://audit.domains/api/deprecation.md
- group: operate
  title: ''
  type: DeprecationSchedule
  url: https://audit.domains/api/deprecation.json
- group: operate
  title: ''
  type: Roadmap
  url: https://audit.domains/api/roadmap.md
- group: operate
  title: ''
  type: SupportLifetime
  url: https://audit.domains/api/deprecation.md
- group: auth
  title: ''
  type: Security
  url: https://audit.domains/api/security-policy.md
- group: auth
  href: https://artifacts.apis.io/audit-domains/well-known/audit-domains-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audit-domains-security.txt
- group: auth
  href: https://artifacts.apis.io/audit-domains/security/audit-domains-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/audit-domains-vulnerability-disclosure.yml
- group: other
  title: ''
  type: RefundPolicy
  url: https://audit.domains/refunds/
- group: auth
  title: ''
  type: Trust
  url: https://audit.domains/api/trust.md
- group: other
  title: ''
  type: Subprocessors
  url: https://audit.domains/api/trust.md
- group: other
  title: ''
  type: ExitAssistance
  url: https://audit.domains/api/trust.md
- group: operate
  title: ''
  type: IncidentNotification
  url: https://audit.domains/api/trust.md
- group: other
  title: ''
  type: BiometricDataPolicy
  url: https://audit.domains/api/trust.md
- group: other
  title: ''
  type: SBOM
  url: https://audit.domains/api/sbom.cdx.json
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://audit.domains/api/ai-transparency.md
- group: other
  title: ''
  type: Methodology
  url: https://audit.domains/methodology/valuation/
- group: agent
  href: https://artifacts.apis.io/audit-domains/mcp/audit-domains-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audit-domains-mcp.yml
- group: agent
  title: ''
  type: MCPServerCard
  url: https://audit.domains/.well-known/mcp/server-card.json
- group: other
  href: https://artifacts.apis.io/audit-domains/a2a/audit-domains-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/audit-domains-a2a.yml
- group: agent
  href: https://artifacts.apis.io/audit-domains/llms/audit-domains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audit-domains-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Domain-Audit
- group: design
  href: https://artifacts.apis.io/audit-domains/conventions/audit-domains-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/audit-domains-conventions.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/conventions/audit-domains-conventions.yml
  title: ''
  type: Conventions
  url: conventions/audit-domains-conventions.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/capabilities/audit-domains-capability-edges.yml
  title: audit.domains Business Capability Map
  type: X-CapabilityMap
  url: capabilities/audit-domains-capability-edges.yml
- group: commercial
  title: ''
  type: Plans
  url: https://audit.domains/api/plans.json
- group: build
  href: https://artifacts.apis.io/audit-domains/integrations/audit-domains-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/audit-domains-integration-edges.yml
- group: agent
  title: ''
  type: AgenticAccess
  url: https://audit.domains/api/agentic-access.json
- group: design
  href: https://artifacts.apis.io/audit-domains/json-ld/audit-domains-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audit-domains-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://audit.domains/api/vocabulary.json
- group: agent
  href: https://artifacts.apis.io/audit-domains/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audit-domains/data-model/audit-domains-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audit-domains-data-model.yml
- group: auth
  title: ''
  type: Authentication
  url: https://audit.domains/auth.md
- group: design
  href: https://artifacts.apis.io/audit-domains/errors/audit-domains-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audit-domains-problem-types.yml
- group: design
  title: ''
  type: Conformance
  url: https://audit.domains/api/conformance.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://audit.domains/llms.txt
- group: other
  title: ''
  type: AgentCard
  url: https://audit.domains/.well-known/agent-card.json
- group: build
  href: https://artifacts.apis.io/audit-domains/mcp/audit-domains-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/audit-domains-tool-crosswalk.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://audit.domains/mcp
- group: auth
  title: ''
  type: SecurityTxt
  url: https://audit.domains/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/audit-domains/well-known/audit-domains-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audit-domains-well-known.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/hosts/audit-domains-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/audit-domains-hosts.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/vendors/audit-domains-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/audit-domains-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://audit.domains/status
- group: company
  title: ''
  type: Blog
  url: https://audit.domains/blog/how-to-value-a-domain-name/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://audit.domains/api/security-policy.md
- group: auth
  href: https://artifacts.apis.io/audit-domains/security/audit-domains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audit-domains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audit.domains/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://audit.domains/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://audit.domains/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://audit.domains/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://audit.domains/developers/
- group: operate
  title: ''
  type: Support
  url: https://audit.domains/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://audit.domains/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://audit.domains/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audit.domains/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audit.domains/privacy/
- group: commercial
  href: https://artifacts.apis.io/audit-domains/terms/audit-domains-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audit-domains-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/privacy/audit-domains-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audit-domains-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audit-domains/eligibility/audit-domains-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audit-domains-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audit-domains/ai-preferences/audit-domains-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audit-domains-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audit-domains/data-license/audit-domains-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audit-domains-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://audit.domains/.well-known/agent-skills/index.json
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://audit.domains/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://audit.domains/privacy/
created: '2026-11-02'
description: audit.domains estimates what a domain name is worth. Its keyed v1 API returns deterministic appraisals with a low and high interval, comparable sales, bulk and batch valuation, recorded-sales search and expiring-domain feeds. A separate machine contract sells appraisals and domain reports to software without an API key, by x402, prepaid balance or card, and a Watch API reports material changes with signed webhooks. It also runs a hosted MCP server and publishes agent skills. API keys are created by the human account owner on a paid plan. Appraise and batch appraisal accept an Idempotency-Key header, and every v1 operation states its retry policy.
image: https://audit.domains/og-image.png
json_schemas:
- name: AgentPurchase
  property_count: 7
  slug: audit-domains-agent-purchase
- name: AgentPurchaseStatus
  property_count: 3
  slug: audit-domains-agent-purchase-status
- name: AgentStatus
  property_count: 2
  slug: audit-domains-agent-status
- name: Appraisal
  property_count: 14
  slug: audit-domains-appraisal
- name: CardAgentPay
  property_count: 8
  slug: audit-domains-card-agent-pay
- name: CardCheckout
  property_count: 5
  slug: audit-domains-card-checkout
- name: Comp
  property_count: 6
  slug: audit-domains-comp
- name: ExpiringPage
  property_count: 6
  slug: audit-domains-expiring-page
- name: Resolve
  property_count: 3
  slug: audit-domains-resolve
- name: SaleRecord
  property_count: 7
  slug: audit-domains-sale-record
- name: WatchUpsertRequest
  property_count: 3
  slug: audit-domains-watch-upsert-request
- name: WatchUpsertResponse
  property_count: 4
  slug: audit-domains-watch-upsert-response
jsonld:
- class_count: 26
  name: Audit Domains Context
  property_count: 152
  slug: audit-domains-context
layout: provider
mcp_servers:
- description: Remote MCP server at audit.domains over streamable HTTP; 61 tools listed.
  name: audit.domains MCP server
  slug: audit-domains
modified: '2026-12-24'
name: audit.domains
nav: Providers
network: true
overview: 'audit.domains publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Appraisals API, Bulk API, and 10 more. Tagged areas include Domain, Valuation, Analytics, Portfolio, and Domain Appraisal.


  The audit.domains catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  audit.domains'' developer surface includes CLI, changelog, sandbox, SDKs, getting-started guide, quickstart, authentication, and 90 more developer resources.'
plans:
- name: audit.domains Plans Pricing
  plan_count: 11
  slug: audit-domains-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 17
  name: audit.domains Rate Limits
  slug: audit-domains-rate-limits
rules:
- authorship: provider
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: audit.domains — provider rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: audit-domains-provider-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: audit.domains API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 4
  slug: audit-domains-rules
score:
  band: exemplar
  composite: 100.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.45
      facet: regulatory
      mean: 15.1
      score: 64.8
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 89.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 105.16
  coverage:
    artifact_dirs: 45
    catalog_earned: 111.0
    catalog_earned_first_party: 47.0
    catalog_gap: 4.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 38.9
  facets:
    access_clarity: 83.0
    contract_governance: 100.0
    contract_quality: 75.5
    developer_ergonomics: 100.0
    discoverability: 96.7
    operational_transparency: 95.2
  previous_composite: 61.1
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 64.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 88.9
screenshot: https://apis.io/screenshots/audit-domains/audit-domains-2026-12-08T193246.png
security:
- kind: authentication
  name: audit.domains Authentication
  slug: audit-domains-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: audit.domains Domain Security
  slug: audit-domains-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: audit.domains Vulnerability Disclosure
  slug: audit-domains-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 13
skills:
- name: appraise-domain-keyed-api
  slug: audit-domains-appraise
  url: https://artifacts.apis.io/audit-domains/skills/audit-domains-appraise.md
- name: run-batch-appraisal
  slug: audit-domains-batch-appraisal
  url: https://artifacts.apis.io/audit-domains/skills/audit-domains-batch-appraisal.md
- name: audit-namespace-perimeter
  slug: audit-namespace-perimeter
  url: https://artifacts.apis.io/audit-domains/skills/audit-namespace-perimeter.md
- name: check-domain-value
  slug: check-domain-value
  url: https://artifacts.apis.io/audit-domains/skills/check-domain-value.md
- name: domain-due-diligence
  slug: domain-due-diligence
  url: https://artifacts.apis.io/audit-domains/skills/domain-due-diligence.md
- name: evaluate-domain-shortlist
  slug: evaluate-domain-shortlist
  url: https://artifacts.apis.io/audit-domains/skills/evaluate-domain-shortlist.md
- name: name-a-business-and-check-domains
  slug: name-a-business-and-check-domains
  url: https://artifacts.apis.io/audit-domains/skills/name-a-business-and-check-domains.md
- name: pick-best-domain-name
  slug: pick-best-domain-name
  url: https://artifacts.apis.io/audit-domains/skills/pick-best-domain-name.md
- name: purchase-appraisal
  slug: purchase-appraisal
  url: https://artifacts.apis.io/audit-domains/skills/purchase-appraisal.md
- name: reuse-domain-evidence
  slug: reuse-domain-evidence
  url: https://artifacts.apis.io/audit-domains/skills/reuse-domain-evidence.md
- name: search-recorded-sales
  slug: search-recorded-sales
  url: https://artifacts.apis.io/audit-domains/skills/search-recorded-sales.md
- name: verify-certificate
  slug: verify-certificate
  url: https://artifacts.apis.io/audit-domains/skills/verify-certificate.md
- name: whois-domain-lookup
  slug: whois-domain-lookup
  url: https://artifacts.apis.io/audit-domains/skills/whois-domain-lookup.md
slug: audit-domains
tags:
- Domain
- Valuation
- Analytics
- Portfolio
- Domain Appraisal
- Marketplace
- Valuation Tools
- Verifiable Certificates
- x402
- MCP
- AI Agents
website: https://audit.domains/
---
