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
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: QorpIQ Agentic Access
  operation_count: 43
  slug: qorpiq-com-agentic-access
  summary_line: 43 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: Check your balance. Free to call.
  name: QorpIQ Account API
  slug: qorpiq-com-account-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: Run one check over up to 25 items in a single call.
  name: QorpIQ Bulk API
  slug: qorpiq-com-bulk-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: 'Check a director by DIN or PAN: status and disqualification, their MCA record, and every company they direct.'
  name: QorpIQ Directors API
  slug: qorpiq-com-directors-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: 'Answer the questions a lender or onboarding team asks about a company: charges, filing health, turnover, MCA penalties and who can sign.'
  name: QorpIQ Due Diligence API
  slug: qorpiq-com-due-diligence-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: 'Structured data from the company''s filed forms: financial statements, annual return, allotments, director changes and the filings list.'
  name: QorpIQ Filings API
  slug: qorpiq-com-filings-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: Find a company by name, read its MCA record and directors, and get its PAN.
  name: QorpIQ Lookup API
  slug: qorpiq-com-lookup-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: Endpoints kept for existing integrations. Not shown in the developer docs.
  name: QorpIQ More API
  slug: qorpiq-com-more-api
- baseURL: https://api.qorpiq.com
  baseurl_source: declared
  description: Verify a PAN, get the business behind a company PAN, check GST registration and returns, and look up the LEI.
  name: QorpIQ Tax IDs API
  slug: qorpiq-com-tax-ids-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/qorpiq-com/capabilities/qorpiq-com-capability-edges.yml
  title: QorpIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/qorpiq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qorpiq-com/agentic-access/qorpiq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qorpiq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qorpiq-com/rules/qorpiq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/qorpiq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/qorpiq-com/json-ld/qorpiq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qorpiq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/qorpiq-com/vocabulary/qorpiq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qorpiq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qorpiq-com/data-model/qorpiq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qorpiq-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/qorpiq-com/authentication/qorpiq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qorpiq-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qorpiq.com
- group: design
  href: https://artifacts.apis.io/qorpiq-com/lifecycle/qorpiq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qorpiq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qorpiq-com/errors/qorpiq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qorpiq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qorpiq-com/conformance/qorpiq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qorpiq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qorpiq-com/llms/qorpiq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qorpiq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/qorpiq-com/hosts/qorpiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qorpiq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qorpiq-com/vendors/qorpiq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qorpiq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qorpiq-com/security/qorpiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qorpiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qorpiq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.qorpiq.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.qorpiq.com/docs/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://api.qorpiq.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.qorpiq.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://qorpiq.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://qorpiq.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qorpiq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qorpiq.com/privacy-policy
created: '2026-11-22'
description: QorpIQ provides a comprehensive platform for Indian company and director data, offering searchable MCA filings, KYB verification, GST verification, and watchlist monitoring. Users can access APIs to retrieve company details, director information, incorporation dates, and financial documents, supporting compliance, risk assessment, and business intelligence workflows across India.
json_schemas:
- name: AllotmentsResponse
  property_count: 12
  slug: qorpiq-com-allotments-response
- name: AnnualReturnResponse
  property_count: 13
  slug: qorpiq-com-annual-return-response
- name: ChargeHistoryResponse
  property_count: 15
  slug: qorpiq-com-charge-history-response
- name: CompanyReportResponse
  property_count: 12
  slug: qorpiq-com-company-report-response
- name: DisclosuresResponse
  property_count: 12
  slug: qorpiq-com-disclosures-response
- name: FreshnessResponse
  property_count: 9
  slug: qorpiq-com-freshness-response
jsonld:
- class_count: 99
  name: Qorpiq Com Context
  property_count: 309
  slug: qorpiq-com-context
layout: provider
modified: '2026-11-22'
name: QorpIQ
nav: Providers
network: true
overview: 'QorpIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Bulk API, Directors API, and 5 more. Tagged areas include Company.


  The QorpIQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QorpIQ''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 18 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: QorpIQ API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 6
  slug: qorpiq-com-rules
score:
  band: developing
  composite: 44.1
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
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 53.5
    discoverability: 60.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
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
security:
- kind: authentication
  name: QorpIQ Authentication
  slug: qorpiq-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QorpIQ Domain Security
  slug: qorpiq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qorpiq-com
tags:
- Company
website: https://qorpiq.com/
---
