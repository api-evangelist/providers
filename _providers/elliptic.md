---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Elliptic Agentic Access
  operation_count: 39
  slug: elliptic-agentic-access
  summary_line: 39 operations · 14 acting
api_count: 6
apis:
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: The Assets API from Elliptic — 1 operation(s) for assets.
  name: Elliptic Assets API
  slug: elliptic-assets-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: The Count Analyses API from Elliptic — 1 operation(s) for count analyses.
  name: Elliptic Count Analyses API
  slug: elliptic-count-analyses-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Retrieve all criteria related to triggering risk rules
  name: Elliptic Criteria API
  slug: elliptic-criteria-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Health check endpoints
  name: Elliptic Health API
  slug: elliptic-health-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Manage risk rules. Currently the same risk rules are used for Navigator and Lens
  name: Elliptic Risk Rules API
  slug: elliptic-risk-rules-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: The Sanctions API from Elliptic — 1 operation(s) for sanctions.
  name: Elliptic Sanctions API
  slug: elliptic-sanctions-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Wallet and transaction screening endpoints
  name: Elliptic Screenings API
  slug: elliptic-screenings-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Run blockchain analysis against one or more transactions. Get and update previously run analyses.
  name: Elliptic Transaction Analyses API
  slug: elliptic-transaction-analyses-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: The Transaction Workflow API from Elliptic — 3 operation(s) for transaction workflow.
  name: Elliptic Transaction Workflow API
  slug: elliptic-transaction-workflow-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Tron blockchain data lookup operations
  name: Elliptic Tron NodeIntelligence API
  slug: elliptic-tron-nodeintelligence-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Manage users
  name: Elliptic Users API
  slug: elliptic-users-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: Run blockchain analysis against one or more wallets. Get and update previously run analyses.
  name: Elliptic Wallet Analyses API
  slug: elliptic-wallet-analyses-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: The Wallet Analyses Count API from Elliptic — 1 operation(s) for wallet analyses count.
  name: Elliptic Wallet Analyses Count API
  slug: elliptic-wallet-analyses-count-api
- baseURL: https://aml-api.elliptic.co
  baseurl_source: declared
  description: The Wallet Workflow API from Elliptic — 2 operation(s) for wallet workflow.
  name: Elliptic Wallet Workflow API
  slug: elliptic-wallet-workflow-api
- baseURL: https://ai-api.elliptic.co
  baseurl_source: declared
  description: 'The customers endpoints are used to manage customers which you have associated analysis with, via the `customer_reference` analysis subject attribute. Currently, the customers endpoints only refer to '
  name: Elliptic Customers API
  slug: elliptic-customers-api
artifact_total: 71
asyncapis:
- description: ''
  name: Elliptic Webhooks
  slug: elliptic-webhooks
collections:
- collection_type: open
  name: AML API OAuth Assets API
  slug: open-elliptic-assets-api
- collection_type: open
  name: AML API OAuth Assets Count Analyses API
  slug: open-elliptic-count-analyses-api
- collection_type: open
  name: AML API OAuth Assets Criteria API
  slug: open-elliptic-criteria-api
- collection_type: open
  name: AML API OAuth Assets Customers API
  slug: open-elliptic-customers-api
- collection_type: open
  name: AML API OAuth Assets Health API
  slug: open-elliptic-health-api
- collection_type: open
  name: AML API OAuth Assets Risk Rules API
  slug: open-elliptic-risk-rules-api
- collection_type: open
  name: AML API OAuth Assets Sanctions API
  slug: open-elliptic-sanctions-api
- collection_type: open
  name: AML API OAuth Assets Screenings API
  slug: open-elliptic-screenings-api
- collection_type: open
  name: AML API OAuth Assets Transaction Analyses API
  slug: open-elliptic-transaction-analyses-api
- collection_type: open
  name: AML API OAuth Assets Transaction Workflow API
  slug: open-elliptic-transaction-workflow-api
- collection_type: open
  name: AML API OAuth Assets Tron NodeIntelligence API
  slug: open-elliptic-tron-nodeintelligence-api
- collection_type: open
  name: AML API OAuth Assets Users API
  slug: open-elliptic-users-api
- collection_type: open
  name: AML API OAuth Assets Wallet Analyses API
  slug: open-elliptic-wallet-analyses-api
- collection_type: open
  name: AML API OAuth Assets Wallet Analyses Count API
  slug: open-elliptic-wallet-analyses-count-api
- collection_type: open
  name: AML API OAuth Assets Wallet Workflow API
  slug: open-elliptic-wallet-workflow-api
common:
- group: docs
  title: ''
  type: APIReference
  url: https://developers.elliptic.co/reference
- group: design
  href: https://artifacts.apis.io/elliptic/rules/elliptic-rules.yml
  title: ''
  type: Spectral
  url: rules/elliptic-rules.yml
- group: design
  href: https://artifacts.apis.io/elliptic/json-ld/elliptic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elliptic-context.jsonld
- group: design
  href: https://artifacts.apis.io/elliptic/vocabulary/elliptic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elliptic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/elliptic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elliptic/asyncapi/elliptic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/elliptic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/elliptic/data-model/elliptic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elliptic-data-model.yml
- group: design
  href: https://artifacts.apis.io/elliptic/errors/elliptic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elliptic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elliptic/conformance/elliptic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elliptic-conformance.yml
- group: other
  href: https://artifacts.apis.io/elliptic/overlays/elliptic-health-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elliptic-health-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/elliptic/llms/elliptic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elliptic-llms.txt
- group: auth
  href: https://artifacts.apis.io/elliptic/well-known/elliptic-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elliptic-help-security.txt
- group: agent
  href: https://artifacts.apis.io/elliptic/well-known/elliptic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elliptic-well-known.yml
- group: other
  href: https://artifacts.apis.io/elliptic/hosts/elliptic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elliptic-hosts.yml
- group: other
  href: https://artifacts.apis.io/elliptic/vendors/elliptic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elliptic-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.elliptic.co/
- group: company
  title: ''
  type: Newsroom
  url: https://www.elliptic.co/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.elliptic.co/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/elliptic/plans/elliptic-plans.yml
  title: ''
  type: Plans
  url: plans/elliptic-plans.yml
- group: operate
  href: https://artifacts.apis.io/elliptic/rate-limits/aml-api.yml
  title: ''
  type: RateLimits
  url: rate-limits/aml-api.yml
- group: commercial
  href: https://artifacts.apis.io/elliptic/finops/elliptic-finops.yml
  title: ''
  type: FinOps
  url: finops/elliptic-finops.yml
- group: other
  href: https://artifacts.apis.io/elliptic/capabilities/elliptic-capability-edges.yml
  title: Elliptic Business Capability Map
  type: CapabilityMap
  url: capabilities/elliptic-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.elliptic.co/
- group: agent
  href: https://artifacts.apis.io/elliptic/agentic-access/elliptic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elliptic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elliptic/security/elliptic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elliptic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elliptic/authentication/elliptic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elliptic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elliptic/scopes/elliptic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/elliptic-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.elliptic.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.elliptic.co/docs
- group: auth
  title: ''
  type: Authentication
  url: https://developers.elliptic.co/docs/authentication-1
- group: build
  title: ''
  type: SDKs
  url: https://developers.elliptic.co/docs/quick-start-sdks
- group: operate
  title: ''
  type: Status
  url: https://status.elliptic.co/
- group: company
  title: ''
  type: Blog
  url: https://www.elliptic.co/blog
- group: operate
  title: ''
  type: Support
  url: https://help.elliptic.co/
- group: other
  title: ''
  type: Dashboard
  url: https://app.elliptic.co
- group: company
  title: ''
  type: Partners
  url: https://www.elliptic.co/partner-program
- group: operate
  title: ''
  type: Contact
  url: https://www.elliptic.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elliptic.co/privacy-policy
- group: other
  href: https://artifacts.apis.io/elliptic/privacy/elliptic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elliptic-privacy-policy.yml
created: '2026-06-14'
description: Elliptic is a blockchain analytics and crypto compliance platform providing REST APIs for transaction screening, wallet risk scoring, entity identification, and AML compliance. Their APIs enable financial institutions, exchanges, and DeFi platforms to automate crypto risk screening across 60+ blockchains, reduce investigation time by up to 90%, and meet AML regulatory requirements with sub-second response times.
finops:
- has_sources: false
  method: generated
  name: Elliptic Finops
  primary_unit: ''
  service_category: ''
  slug: elliptic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elliptic.png
json_schemas:
- name: AnalysisSubject
  property_count: 8
  slug: elliptic-analysis-subject
- name: Category
  property_count: 3
  slug: elliptic-category
- name: Contribution
  property_count: 9
  slug: elliptic-contribution
- name: Customer
  property_count: 13
  slug: elliptic-customer
- name: EvaluationDetailForGetAll
  property_count: 4
  slug: elliptic-evaluation-detail-for-get-all
- name: MaxRiskTrigger
  property_count: 2
  slug: elliptic-max-risk-trigger
- name: NodeLookupRequest
  property_count: 3
  slug: elliptic-node-lookup-request
- name: QueryPendingResponse
  property_count: 2
  slug: elliptic-query-pending-response
- name: QueryResponse
  property_count: 2
  slug: elliptic-query-response
- name: QuerySucceededResponse
  property_count: 4
  slug: elliptic-query-succeeded-response
- name: RiskGraphEntities
  property_count: 2
  slug: elliptic-risk-graph-entities
- name: RiskGraphEntity
  property_count: 7
  slug: elliptic-risk-graph-entity
- name: RiskRule
  property_count: 10
  slug: elliptic-risk-rule
- name: SanctionResponse
  property_count: 5
  slug: elliptic-sanction-response
- name: SummaryResult
  property_count: 2
  slug: elliptic-summary-result
- name: TransactionAnalysisBatchResponse
  property_count: 0
  slug: elliptic-transaction-analysis-batch-response
- name: TransactionAnalysisRequestBatch
  property_count: 0
  slug: elliptic-transaction-analysis-request-batch
- name: TransactionAnalysisType
  property_count: 0
  slug: elliptic-transaction-analysis-type
- name: TransactionLookupRequest
  property_count: 2
  slug: elliptic-transaction-lookup-request
- name: UsersResponse
  property_count: 0
  slug: elliptic-users-response
- name: WalletAnalysisResponse
  property_count: 27
  slug: elliptic-wallet-analysis-response
- name: WalletAnalysisSubject
  property_count: 4
  slug: elliptic-wallet-analysis-subject
- name: WalletAnalysisType
  property_count: 0
  slug: elliptic-wallet-analysis-type
- name: WalletAssertedLabel
  property_count: 8
  slug: elliptic-wallet-asserted-label
- name: WalletLookupRequest
  property_count: 3
  slug: elliptic-wallet-lookup-request
- name: WalletRequestBatch
  property_count: 0
  slug: elliptic-wallet-request-batch
jsonld:
- class_count: 43
  name: Elliptic Context
  property_count: 130
  slug: elliptic-context
- class_count: 0
  name: Elliptic Context
  property_count: 0
  slug: elliptic
layout: provider
modified: '2026-06-14'
name: Elliptic
nav: Providers
network: true
overview: 'Elliptic publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Assets API, Count Analyses API, Criteria API, and 12 more. Tagged areas include Blockchain, Cryptocurrency, Compliance, AML, and Transaction Screening.


  The Elliptic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 1 Spectral governance ruleset.


  Elliptic''s developer surface includes API reference, getting-started guide, authentication, developer portal, documentation, status page, engineering blog, and 32 more developer resources.'
plans:
- name: Elliptic Plans
  plan_count: 1
  slug: elliptic-plans
random_paper: 14
rate_limits:
- limit_count: 5
  name: Aml Api
  slug: aml-api
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Elliptic API Rules
  rule_count: 59
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 19
  slug: elliptic-rules
scopes:
- name: Elliptic Scopes
  scope_count: 2
  slug: elliptic-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.05
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 79.0
    developer_ergonomics: 64.5
    discoverability: 91.1
    operational_transparency: 23.8
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 93.3
      derived: 0
      marker_coverage: 86.7
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/elliptic/elliptic-2026-06-20T180613.png
security:
- kind: authentication
  name: Elliptic Authentication
  slug: elliptic-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Elliptic Domain Security
  slug: elliptic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: elliptic-list-customers
  slug: elliptic-list-customers
  url: https://artifacts.apis.io/elliptic/skills/elliptic-list-customers.md
- name: elliptic-run-batch-analyses
  slug: elliptic-run-batch-analyses
  url: https://artifacts.apis.io/elliptic/skills/elliptic-run-batch-analyses.md
- name: elliptic-transaction-workflow-update
  slug: elliptic-transaction-workflow-update
  url: https://artifacts.apis.io/elliptic/skills/elliptic-transaction-workflow-update.md
- name: elliptic-wallet-workflow-update
  slug: elliptic-wallet-workflow-update
  url: https://artifacts.apis.io/elliptic/skills/elliptic-wallet-workflow-update.md
slug: elliptic
tags:
- Blockchain
- Cryptocurrency
- Compliance
- AML
- Transaction Screening
- Wallet Screening
- Risk Scoring
- Analytics
website: https://www.elliptic.co/
---
