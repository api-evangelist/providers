---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: ASPERN Agentic Access
  operation_count: 108
  slug: aspern-org-agentic-access
  summary_line: 108 operations · 16 acting
api_count: 1
apis:
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 1
  description: Your balance, quota, plans and this document.
  name: ASPERN Account API
  slug: aspern-org-account-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Agents API from ASPERN — 8 operation(s) for agents.
  name: ASPERN Agents API
  slug: aspern-org-agents-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  description: Watches you arm, and the webhooks they fire.
  name: ASPERN Alerts API
  slug: aspern-org-alerts-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: Whether a sequence is intact, checkable without trusting us.
  name: ASPERN Attestation API
  slug: aspern-org-attestation-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Capital API from ASPERN — 3 operation(s) for capital.
  name: ASPERN Capital API
  slug: aspern-org-capital-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Commerce API from ASPERN — 3 operation(s) for commerce.
  name: ASPERN Commerce API
  slug: aspern-org-commerce-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  description: The Crowding API from ASPERN — 1 operation(s) for crowding.
  name: ASPERN Crowding API
  slug: aspern-org-crowding-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: Series over time. Every point is a measurement taken then, never a backfill of what we believe now.
  name: ASPERN History API
  slug: aspern-org-history-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  description: Commit to a decision before executing, reveal it afterwards, and let anyone check the two match.
  name: ASPERN Judgement API
  slug: aspern-org-judgement-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: The market around a position, crowding, correlation, who leads and who follows.
  name: ASPERN Market API
  slug: aspern-org-market-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  conformant_ops: 2
  description: What we think of a strategy. Free, the argument is worth more to us published than sold.
  name: ASPERN Ratings API
  slug: aspern-org-ratings-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  description: What each vault and operator actually did, read from the chain rather than reported to us.
  name: ASPERN Record API
  slug: aspern-org-record-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  description: The Reference API from ASPERN — 3 operation(s) for reference.
  name: ASPERN Reference API
  slug: aspern-org-reference-api
- baseURL: https://aspern.org/api
  baseurl_source: declared
  description: 'What a shock costs you: look-through exposure, liquidation distance, forced selling.'
  name: ASPERN Risk API
  slug: aspern-org-risk-api
artifact_total: 77
asyncapis:
- description: ''
  name: Aspern Org Webhooks
  slug: aspern-org-webhooks
common:
- group: other
  href: https://artifacts.apis.io/aspern-org/capabilities/aspern-org-capability-edges.yml
  title: ASPERN Business Capability Map
  type: CapabilityMap
  url: capabilities/aspern-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aspern-org/agentic-access/aspern-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aspern-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aspern-org/rules/aspern-org-rules.yml
  title: ''
  type: Spectral
  url: rules/aspern-org-rules.yml
- group: design
  href: https://artifacts.apis.io/aspern-org/json-ld/aspern-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aspern-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/aspern-org/vocabulary/aspern-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aspern-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aspern-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aspern-org/asyncapi/aspern-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aspern-org-webhooks.yml
- group: design
  href: https://artifacts.apis.io/aspern-org/data-model/aspern-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aspern-org-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aspern-org/security/aspern-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aspern-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/aspern-org/errors/aspern-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aspern-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aspern-org/conformance/aspern-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aspern-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aspern-org/llms/aspern-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspern-org-llms.txt
- group: other
  href: https://artifacts.apis.io/aspern-org/a2a/aspern-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aspern-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aspern-org/mcp/aspern-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aspern-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aspern-org/well-known/aspern-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aspern-org-security.txt
- group: agent
  href: https://artifacts.apis.io/aspern-org/well-known/aspern-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aspern-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/aspern-org/hosts/aspern-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aspern-org-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aspern.org/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://aspern.org/changelog
- group: auth
  href: https://artifacts.apis.io/aspern-org/authentication/aspern-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aspern-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aspern-org/security/aspern-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aspern-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aspern-org/security/aspern-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspern-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aspern.org/
- group: docs
  title: ''
  type: APIReference
  url: https://aspern.org/api/v1/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://aspern.org/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://aspern.org/overview
- group: operate
  title: ''
  type: Support
  url: https://aspern.org/support
- group: commercial
  title: ''
  type: Pricing
  url: https://aspern.org/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aspern.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aspern.org/privacy
- group: start
  title: ''
  type: SignUp
  url: https://aspern.org/signup
- group: start
  title: ''
  type: Login
  url: https://aspern.org/login
- group: commercial
  href: https://artifacts.apis.io/aspern-org/terms/aspern-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aspern-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aspern-org/privacy/aspern-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aspern-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aspern-org/eligibility/aspern-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aspern-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aspern-org/data-license/aspern-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aspern-org-data-license.yml
created: '2026-11-01'
description: ASPERN provides independent financial intelligence for autonomous capital, aggregating evidence about agent‑managed vaults, capital flows, crowding, liquidation stress, and survivorship across blockchain networks. The platform offers real‑time data on vault holdings, transaction volumes, and risk metrics, enabling agents and investors to assess exposure and make informed decisions.
image: https://aspern.org/opengraph-image?bb467bc75b05ae90
json_schemas:
- name: AccountDocument
  property_count: 3
  slug: aspern-org-account-document
- name: AgentChanges
  property_count: 3
  slug: aspern-org-agent-changes
- name: AgentProfile
  property_count: 3
  slug: aspern-org-agent-profile
- name: AgentsPayersData
  property_count: 3
  slug: aspern-org-agents-payers-data
- name: AgentsRailsData
  property_count: 3
  slug: aspern-org-agents-rails-data
- name: AgentsWorkData
  property_count: 3
  slug: aspern-org-agents-work-data
- name: AnalyticalDocument
  property_count: 3
  slug: aspern-org-analytical-document
- name: AssetsData
  property_count: 3
  slug: aspern-org-assets-data
- name: AssetsDenominationsData
  property_count: 3
  slug: aspern-org-assets-denominations-data
- name: AttestationDocument
  property_count: 3
  slug: aspern-org-attestation-document
- name: CapitalCoverage
  property_count: 3
  slug: aspern-org-capital-coverage
- name: CascadeData
  property_count: 3
  slug: aspern-org-cascade-data
- name: ChangesData
  property_count: 3
  slug: aspern-org-changes-data
- name: CollateralCrowdDocument
  property_count: 3
  slug: aspern-org-collateral-crowd-document
- name: CommitRequest
  property_count: 3
  slug: aspern-org-commit-request
- name: CounterpartyAgentList
  property_count: 3
  slug: aspern-org-counterparty-agent-list
- name: CounterpartyCheck
  property_count: 3
  slug: aspern-org-counterparty-check
- name: CounterpartySummary
  property_count: 3
  slug: aspern-org-counterparty-summary
- name: CoverageMeasures
  property_count: 3
  slug: aspern-org-coverage-measures
- name: CrowdingDocument
  property_count: 3
  slug: aspern-org-crowding-document
- name: CrowdingHistoryData
  property_count: 3
  slug: aspern-org-crowding-history-data
- name: DifferencesData
  property_count: 3
  slug: aspern-org-differences-data
- name: EndpointCoverage
  property_count: 3
  slug: aspern-org-endpoint-coverage
- name: EvidenceRegressions
  property_count: 3
  slug: aspern-org-evidence-regressions
- name: ExitRegister
  property_count: 3
  slug: aspern-org-exit-register
- name: FreshnessData
  property_count: 3
  slug: aspern-org-freshness-data
- name: FundingData
  property_count: 3
  slug: aspern-org-funding-data
- name: HistoryCapitalData
  property_count: 3
  slug: aspern-org-history-capital-data
- name: IndexData
  property_count: 3
  slug: aspern-org-index-data
- name: LeadFollowData
  property_count: 3
  slug: aspern-org-lead-follow-data
- name: MarketsData
  property_count: 3
  slug: aspern-org-markets-data
- name: OperatorCheck
  property_count: 3
  slug: aspern-org-operator-check
- name: PaymentInspectRequest
  property_count: 6
  slug: aspern-org-payment-inspect-request
- name: PaymentInspected
  property_count: 3
  slug: aspern-org-payment-inspected
- name: PerimeterData
  property_count: 3
  slug: aspern-org-perimeter-data
- name: PlansDocument
  property_count: 3
  slug: aspern-org-plans-document
- name: PlatformList
  property_count: 3
  slug: aspern-org-platform-list
- name: PopulationsDocument
  property_count: 3
  slug: aspern-org-populations-document
- name: ReceiptRecorded
  property_count: 3
  slug: aspern-org-receipt-recorded
- name: ReceiptRequest
  property_count: 9
  slug: aspern-org-receipt-request
- name: RegistryData
  property_count: 3
  slug: aspern-org-registry-data
- name: RegistryDeclaration
  property_count: 19
  slug: aspern-org-registry-declaration
- name: ResolveQuestion
  property_count: 0
  slug: aspern-org-resolve-question
- name: ResolveResultData
  property_count: 3
  slug: aspern-org-resolve-result-data
- name: RevealRequest
  property_count: 4
  slug: aspern-org-reveal-request
- name: RevenueData
  property_count: 3
  slug: aspern-org-revenue-data
- name: RwaData
  property_count: 3
  slug: aspern-org-rwa-data
- name: ServiceData
  property_count: 3
  slug: aspern-org-service-data
- name: SubjectWatchSet
  property_count: 3
  slug: aspern-org-subject-watch-set
- name: TradingData
  property_count: 3
  slug: aspern-org-trading-data
- name: VaultCheck
  property_count: 3
  slug: aspern-org-vault-check
- name: VaultsEarned
  property_count: 3
  slug: aspern-org-vaults-earned
- name: VaultsRiskDimensions
  property_count: 3
  slug: aspern-org-vaults-risk-dimensions
- name: WatchRequest
  property_count: 3
  slug: aspern-org-watch-request
jsonld:
- class_count: 120
  name: Aspern Org Context
  property_count: 193
  slug: aspern-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at aspern.org.
  name: ASPERN MCP Server
  slug: aspern-org-mcp-yml
modified: '2026-11-01'
name: ASPERN
nav: Providers
network: true
overview: 'ASPERN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Agents API, Alerts API, and 11 more. Tagged areas include Finance, Blockchain, Artificial Intelligence, Data, and Intelligence.


  The ASPERN catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ASPERN''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, pricing, and 29 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ASPERN API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 12
  slug: aspern-org-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.29
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aspern-org/aspern-org-2026-12-08T193037.png
security:
- kind: authentication
  name: ASPERN Authentication
  slug: aspern-org-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ASPERN Domain Security
  slug: aspern-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ASPERN Vulnerability Disclosure
  slug: aspern-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: vaults
  slug: aspern-org-vaults
  url: https://artifacts.apis.io/aspern-org/skills/aspern-org-vaults.md
slug: aspern-org
tags:
- Finance
- Blockchain
- Artificial Intelligence
- Data
- Intelligence
website: https://aspern.org/
---
