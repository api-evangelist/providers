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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 2
  name: DBT Capital Agentic Access
  operation_count: 306
  slug: dbt-se-agentic-access
  summary_line: 306 operations · 115 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: The Agents API from DBT Capital — 1 operation(s) for agents.
  name: DBT Capital Agents API
  slug: dbt-se-agents-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Banking and payment operations
  name: DBT Capital Banking API
  slug: dbt-se-banking-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Bookkeeping and accounting
  name: DBT Capital Bookkeeping API
  slug: dbt-se-bookkeeping-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Document management
  name: DBT Capital Documents API
  slug: dbt-se-documents-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: File operations
  name: DBT Capital Files API
  slug: dbt-se-files-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  conformant_ops: 2
  description: Identity and authentication
  name: DBT Capital Identity API
  slug: dbt-se-identity-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: AI and language model operations
  name: DBT Capital LLM API
  slug: dbt-se-llm-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Email and notification delivery
  name: DBT Capital Notification API
  slug: dbt-se-notification-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Client portfolio management
  name: DBT Capital Portfolio API
  slug: dbt-se-portfolio-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Prospect and deal management
  name: DBT Capital Prospect API
  slug: dbt-se-prospect-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Regulatory and compliance records
  name: DBT Capital Regulatory Records API
  slug: dbt-se-regulatory-records-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: UC credit information
  name: DBT Capital UC API
  slug: dbt-se-uc-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: File uploads
  name: DBT Capital Upload API
  slug: dbt-se-upload-api
- baseURL: https://api.p.dbt.se
  baseurl_source: declared
  description: Analysis workbooks and models
  name: DBT Capital Workbooks API
  slug: dbt-se-workbooks-api
artifact_total: 66
common:
- group: other
  href: https://artifacts.apis.io/dbt-se/capabilities/dbt-se-capability-edges.yml
  title: DBT Capital Business Capability Map
  type: CapabilityMap
  url: capabilities/dbt-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dbt-se/agentic-access/dbt-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dbt-se-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dbt-se/rules/dbt-se-rules.yml
  title: ''
  type: Spectral
  url: rules/dbt-se-rules.yml
- group: design
  href: https://artifacts.apis.io/dbt-se/json-ld/dbt-se-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dbt-se-context.jsonld
- group: design
  href: https://artifacts.apis.io/dbt-se/vocabulary/dbt-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dbt-se-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dbt-se/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dbt-se/data-model/dbt-se-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dbt-se-data-model.yml
- group: design
  href: https://artifacts.apis.io/dbt-se/errors/dbt-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dbt-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dbt-se/conformance/dbt-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dbt-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dbt-se/llms/dbt-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dbt-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/dbt-se/well-known/dbt-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dbt-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/dbt-se/hosts/dbt-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dbt-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/dbt-se/vendors/dbt-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dbt-se-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.dbt.se/press
- group: auth
  href: https://artifacts.apis.io/dbt-se/authentication/dbt-se-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dbt-se-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dbt-se/security/dbt-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbt-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dbt.se/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dbt.se/foretagslan
- group: operate
  title: ''
  type: Support
  url: https://www.dbt.se/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dbt.se/privacy-policy
- group: other
  href: https://artifacts.apis.io/dbt-se/privacy/dbt-se-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dbt-se-privacy-policy.yml
created: '2026-10-15'
description: DBT Capital provides corporate loans to growing businesses in Sweden, offering financing from 5 to 150 million SEK for acquisitions, growth, refinancing, or working capital. The company emphasizes flexible loan terms and partners with the European Investment Fund (EIF) to guarantee financing, aiming to support companies throughout their development stages.
image: https://www.dbt.se/hubfs/Google%20omslagsbild.png
json_schemas:
- name: BankAccount
  property_count: 7
  slug: dbt-se-bank-account
- name: BaseSummationAccountPlanAdjustmentRequestBody
  property_count: 3
  slug: dbt-se-base-summation-account-plan-adjustment-request-body
- name: BatchGetRequirementsResponseBody
  property_count: 0
  slug: dbt-se-batch-get-requirements-response-body
- name: BatchUpsertRequirementRequestBody
  property_count: 0
  slug: dbt-se-batch-upsert-requirement-request-body
- name: CalendarEventResponseBody
  property_count: 10
  slug: dbt-se-calendar-event-response-body
- name: CaseContactResponseBody
  property_count: 6
  slug: dbt-se-case-contact-response-body
- name: CaseKyc
  property_count: 4
  slug: dbt-se-case-kyc
- name: CollateralValuationResponseBody
  property_count: 15
  slug: dbt-se-collateral-valuation-response-body
- name: CreateRelationRequestBody
  property_count: 0
  slug: dbt-se-create-relation-request-body
- name: DBTStaffMember
  property_count: 11
  slug: dbt-se-dbtstaff-member
- name: DocumentRelationPostRequestBody
  property_count: 0
  slug: dbt-se-document-relation-post-request-body
- name: EnrichedDocumentWithSummary
  property_count: 15
  slug: dbt-se-enriched-document-with-summary
- name: EvaluationRequirementResponseBody
  property_count: 6
  slug: dbt-se-evaluation-requirement-response-body
- name: ExcelFile
  property_count: 0
  slug: dbt-se-excel-file
- name: FlexScores
  property_count: 6
  slug: dbt-se-flex-scores
- name: GenerateAiReportRequestBody
  property_count: 3
  slug: dbt-se-generate-ai-report-request-body
- name: GenerateAiReportResponse
  property_count: 1
  slug: dbt-se-generate-ai-report-response
- name: getCorporatePledgesFetchStatusResponse
  property_count: 0
  slug: dbt-se-get-corporate-pledges-fetch-status-response
- name: getCorporatePledgesResponse
  property_count: 0
  slug: dbt-se-get-corporate-pledges-response
- name: GetDocumentsV2RequestBody
  property_count: 7
  slug: dbt-se-get-documents-v2-request-body
- name: GetExcelRequestBody
  property_count: 3
  slug: dbt-se-get-excel-request-body
- name: GetLGDPotentialResponseBody
  property_count: 4
  slug: dbt-se-get-lgdpotential-response-body
- name: GetNotificationDeliveriesStatusResponse
  property_count: 1
  slug: dbt-se-get-notification-deliveries-status-response
- name: GetReportsAnalysisResponseBody
  property_count: 1
  slug: dbt-se-get-reports-analysis-response-body
- name: GetSessionResponseBody
  property_count: 0
  slug: dbt-se-get-session-response-body
- name: GetSummaryResponse
  property_count: 9
  slug: dbt-se-get-summary-response
- name: HealthChecksResolvedStatusResponseBody
  property_count: 2
  slug: dbt-se-health-checks-resolved-status-response-body
- name: HubspotDeal
  property_count: 10
  slug: dbt-se-hubspot-deal
- name: HubspotDealsResponse
  property_count: 1
  slug: dbt-se-hubspot-deals-response
- name: IngestFileDocumentResponseBody
  property_count: 15
  slug: dbt-se-ingest-file-document-response-body
- name: LatestRiskForecastResponse
  property_count: 2
  slug: dbt-se-latest-risk-forecast-response
- name: ListSummariesResponse
  property_count: 2
  slug: dbt-se-list-summaries-response
- name: OrgOwnershipRequest
  property_count: 0
  slug: dbt-se-org-ownership-request
- name: OrganizationLookupResponseBody
  property_count: 0
  slug: dbt-se-organization-lookup-response-body
- name: Organization
  property_count: 8
  slug: dbt-se-organization
- name: PortfolioOrganization
  property_count: 22
  slug: dbt-se-portfolio-organization
- name: ProfileResponseBody
  property_count: 9
  slug: dbt-se-profile-response-body
- name: PutUploadRequestBody
  property_count: 4
  slug: dbt-se-put-upload-request-body
- name: requestCorporatePledgesBody
  property_count: 1
  slug: dbt-se-request-corporate-pledges-body
- name: requestCorporatePledgesResponse
  property_count: 0
  slug: dbt-se-request-corporate-pledges-response
- name: SendContactsEmailRequestBody
  property_count: 0
  slug: dbt-se-send-contacts-email-request-body
- name: SendContactsEmailResponse
  property_count: 2
  slug: dbt-se-send-contacts-email-response
- name: Session
  property_count: 12
  slug: dbt-se-session
- name: StiborRateResponse
  property_count: 1
  slug: dbt-se-stibor-rate-response
- name: ThresholdsResponse
  property_count: 4
  slug: dbt-se-thresholds-response
- name: UploadResponseBody
  property_count: 0
  slug: dbt-se-upload-response-body
jsonld:
- class_count: 120
  name: Dbt Se Context
  property_count: 199
  slug: dbt-se-context
layout: provider
modified: '2026-10-15'
name: DBT Capital
nav: Providers
network: true
overview: 'DBT Capital publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agents API, Banking API, Bookkeeping API, and 11 more. Tagged areas include Company, Finance, Loans, Sweden, and Business.


  The DBT Capital catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DBT Capital''s developer surface includes authentication, documentation, support, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: DBT Capital API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 5
  slug: dbt-se-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.83
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 27.3
    discoverability: 85.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/dbt-se/dbt-se-2026-11-03T130347.png
security:
- kind: authentication
  name: DBT Capital Authentication
  slug: dbt-se-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: DBT Capital Domain Security
  slug: dbt-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: dbt-se-fetch-organization-kyc
  slug: dbt-se-fetch-organization-kyc
  url: https://artifacts.apis.io/dbt-se/skills/dbt-se-fetch-organization-kyc.md
slug: dbt-se
tags:
- Company
- Finance
- Loans
- Sweden
- Business
website: https://dbt.se/
---
