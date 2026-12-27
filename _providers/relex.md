---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: Endpoints for managing and retrieving customer-specific environment configurations.
  name: RELEX Solutions Environments API
  phrasing_intents:
  - id: get-environments
    intent: List environments for a customer
    question: Which environments does my RELEX customer account have?
  phrasing_ops: 1
  slug: relex-environments-api
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: Endpoints for fetching files and jobs event data.
  name: RELEX Solutions Events API
  phrasing_intents:
  - id: get-file-events
    intent: List file events for a customer environment
    question: What file events happened in my RELEX environment recently?
  - id: get-job-events
    intent: List job execution events for a customer
    question: What job executions ran on my RELEX environment?
  phrasing_ops: 2
  slug: relex-events-api
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: Endpoint that report on the Monitoring API operational and readiness status.
  name: RELEX Solutions Health API
  phrasing_intents:
  - id: get-health
    intent: Check service availability
    question: Is the RELEX service up and responding?
  phrasing_ops: 1
  slug: relex-health-api
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: The namespace for master data contains the different endpoints for transferring master data.
  name: RELEX Solutions Master data API
  phrasing_intents:
  - id: PostAssortments
    intent: Create or update product assortments
    question: How do I load the product list used for planograms?
  - id: PostBarcodes
    intent: Create or update EAN barcodes
    question: How do I add or update EAN barcodes?
  - id: PostBillsOfMaterials
    intent: Create or update bills of materials
    question: How do I load the bill-of-materials for products?
  - id: PostBrackets
    intent: Create or update brackets
    question: How do I create or update brackets for coordination groups or supplier-locations?
  - id: PostCampaigns
    intent: Create or update campaigns
    question: How do I create a new campaign?
  - id: DeleteCampaigns
    intent: Delete campaigns
    question: How do I delete a campaign?
  - id: PostChains
    intent: Create or update chains
    question: How do I create a chain of stores?
  - id: PostClusters
    intent: Create or update clusters
    question: How do I create clusters for planogram assignments?
  phrasing_ops: 61
  slug: relex-master-data-api
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: The namespace for metadata contains the different endpoints for API metadata.
  name: RELEX Solutions Metadata API
  phrasing_intents:
  - id: GetVersion
    intent: Get the metadata service version
    question: Which version of the RELEX metadata service am I connected to?
  - id: GetErrors
    intent: List metadata service errors
    question: What errors has the metadata service logged recently?
  - id: GetHealth
    intent: Check the metadata service health
    question: Is the metadata service up and responding?
  phrasing_ops: 3
  slug: relex-metadata-api
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: The Monitoring API exposes a Prometheus-compatible metrics endpoint at `/api/v1/{customer_id}/metrics`. The metrics available over this endpoint give quantitative insight into the throughput, latency,
  name: RELEX Solutions Metrics API
  phrasing_intents:
  - id: get-metrics
    intent: Get customer monitoring metrics in Prometheus format
    question: Where can I get Prometheus metrics for my RELEX customer?
  phrasing_ops: 1
  slug: relex-metrics-api
- baseURL: https://eu.rest.relexsolutions.com
  baseurl_source: declared
  description: The namespace for transaction data contains the different endpoints for inventory transactions, balance and open order information.
  name: RELEX Solutions Transactions API
  phrasing_intents:
  - id: PostAdjustments
    intent: Correct inventory balances
    question: How do I correct a stock imbalance with an adjustment?
  - id: PostBalances
    intent: Record current physical stock
    question: How do I report the current physical stock level?
  - id: PostBatchBalances
    intent: Record batched stock by expiry
    question: How do I split stock into batches based on spoiling date?
  - id: PostDailySales
    intent: Report daily sales aggregates
    question: How do I send daily sales totals instead of POS data?
  - id: PostDcTransactions
    intent: Record transactions for distribution centers
    question: How do I separate distribution center transactions from store ones?
  - id: PostDeliveries
    intent: Record goods received or returned
    question: How do I record goods received into stock?
  - id: PostEndCustomerTransactions
    intent: Maintain end customer transaction data
    question: How do I keep end customer transaction data up to date?
  - id: PostFootfallCounts
    intent: Report store footfall counts
    question: How do I send footfall counts for stores?
  phrasing_ops: 27
  slug: relex-transactions-api
artifact_total: 19
asyncapis:
- description: ''
  name: Relex Data Api Webhooks
  slug: relex-data-api-webhooks
common:
- group: other
  href: https://artifacts.apis.io/relex/capabilities/relex-capability-edges.yml
  title: RELEX Solutions Business Capability Map
  type: CapabilityMap
  url: capabilities/relex-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/relex/overlays/relex-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/relex-data-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/relex/overlays/relex-monitoring-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/relex-monitoring-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/relex/security/relex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/relex/security/relex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relex/security/relex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.relexsolutions.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.relexsolutions.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.relexsolutions.com/integrations/
- group: docs
  title: ''
  type: APIReference
  url: https://www.relexsolutions.com/api/retail-restapi-example-customer.html
- group: operate
  title: ''
  type: Support
  url: https://www.relexsolutions.com/customer-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.relexsolutions.com/community-portal/
- group: company
  title: ''
  type: Blog
  url: https://www.relexsolutions.com/careers/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relex
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.relexsolutions.com/policy/terms-of-use-website/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relexsolutions.com/policy/privacy-policy-relex-website/
- group: auth
  title: ''
  type: Compliance
  url: https://www.relexsolutions.com/security-compliance/
- group: auth
  title: ''
  type: Security
  url: https://www.relexsolutions.com/policy/vulnerability-disclosure/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.relexsolutions.com/
- group: docs
  href: https://artifacts.apis.io/relex/openapi/_original/relex-data-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/relex-data-api-openapi.json
- group: auth
  href: https://artifacts.apis.io/relex/authentication/relex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relex/scopes/relex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/relex-scopes.yml
- group: agent
  href: https://artifacts.apis.io/relex/well-known/relex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relex-well-known.yml
- group: design
  href: https://artifacts.apis.io/relex/conventions/relex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relex-conventions.yml
- group: design
  href: https://artifacts.apis.io/relex/conventions/relex-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/relex-conventions.yml
- group: design
  href: https://artifacts.apis.io/relex/errors/relex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relex/lifecycle/relex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/relex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/relex/lifecycle/relex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/relex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/relex/rate-limits/relex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/relex/plans/relex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relex/conformance/relex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relex-conformance.yml
- group: design
  href: https://artifacts.apis.io/relex/data-model/relex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relex-data-model.yml
- group: start
  href: https://artifacts.apis.io/relex/sandbox/relex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/relex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/relex/asyncapi/relex-data-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relex-data-api-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/relex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/relex/llms/relex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relex-llms.txt
- group: build
  href: https://artifacts.apis.io/relex/packages/relex-packages.yml
  title: ''
  type: Packages
  url: packages/relex-packages.yml
- group: commercial
  href: https://artifacts.apis.io/relex/terms/relex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/relex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/relex/privacy/relex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/relex/compliance/relex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/relex-compliance.yml
- group: other
  href: https://artifacts.apis.io/relex/eligibility/relex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/relex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/relex/data-license/relex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/relex-data-license.yml
created: '2026-08-26'
description: 'RELEX Solutions is a Helsinki-headquartered supply chain and retail planning software company whose unified platform covers demand forecasting, inventory and replenishment, space and assortment, pricing and promotions, workforce and store operations, and integrated business planning for retailers, wholesalers and consumer goods manufacturers. Its developer surface is deliberately narrow and integration-centric: customer data reaches the platform through the RELEX Data API (an OpenAPI 3.1 REST contract with 91 operations across master data, transactions, metadata and customer-specific custom resources), a Batch API over Azure Blob Storage or SFTP, a bi-directional SAP Connector, and Snowflake data sharing, while operational visibility is exposed through the RELEX Monitoring API for file and job events. Both APIs are secured with OAuth 2.0 client credentials against RELEX Identity, publish RFC 7807 problem responses, and are documented publicly as ReDoc reference pages, while
  the full RELEX Developer Portal at docs.relexsolutions.com sits behind an Auth0 login.'
finops:
- has_sources: true
  method: derived
  name: RELEX Solutions Finops
  primary_unit: ''
  service_category: ''
  slug: relex-finops
  template: true
image: https://s32519.pcdn.co/wp-content/uploads/2024/01/RELEX-logo-1200x627-social.png
layout: provider
modified: '2026-09-16'
name: RELEX Solutions
nav: Providers
network: true
overview: 'RELEX Solutions publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Environments API, Events API, Health API, and 4 more. Tagged areas include Supply Chain, Retail, Demand Planning, Inventory, and Forecasting.


  The RELEX Solutions catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  RELEX Solutions'' developer surface includes documentation, API reference, support, engineering blog, authentication, sandbox, and 36 more developer resources.'
plans:
- name: RELEX Solutions Plans Pricing
  plan_count: 0
  slug: relex-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: RELEX Solutions Rate Limits
  slug: relex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: RELEX Solutions API Rules
  rule_count: 70
  severity_counts:
    error: 56
    hint: 0
    info: 6
    warn: 8
  slug: relex-rules
scopes:
- name: RELEX Solutions Scopes
  scope_count: 51
  slug: relex-scopes
  summary_line: 51 scopes
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.98
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 62.7
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 56.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/relex/relex-2026-09-02T153336.png
security:
- kind: authentication
  name: RELEX Solutions Authentication
  slug: relex-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: RELEX Solutions Domain Security
  slug: relex-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: RELEX Solutions Vulnerability Disclosure
  slug: relex-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: RELEX Solutions Trust Center
  slug: relex-trust-center
  summary_line: ISO/IEC 27001:2013, SOC 2 (ISAE 3000), GDPR
skill_count: 2
skills:
- name: relex-collect-planning-output
  slug: relex-collect-planning-output
  url: https://artifacts.apis.io/relex/skills/relex-collect-planning-output.md
- name: relex-ingest-transaction-batch
  slug: relex-ingest-transaction-batch
  url: https://artifacts.apis.io/relex/skills/relex-ingest-transaction-batch.md
slug: relex
tags:
- Supply Chain
- Retail
- Demand Planning
- Inventory
- Forecasting
- Pricing
- Enterprise Software
- Data Integration
- Company
website: https://www.relexsolutions.com/
---
