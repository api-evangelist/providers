---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Documents API from LeaseAccelerator — 4 operation(s) for documents.
  name: LeaseAccelerator Documents API
  phrasing_intents:
  - id: AddUpdateArtifact
    intent: Add or update a document in a deal
    question: How do I upload a new lease document into an existing deal?
  - id: AttachFile
    intent: Attach a file to a deal
    question: How do I attach a PDF to a deal?
  - id: CaptureDocumentId
    intent: Record an ERP journal entry in LeaseAccelerator
    question: How do I tell LeaseAccelerator that a journal entry was posted from the ERP?
  - id: GetDocumentsforDeal
    intent: List documents in a deal
    question: What documents are attached to a deal?
  phrasing_ops: 4
  slug: leaseaccelerator-documents-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Events API from LeaseAccelerator — 5 operation(s) for events.
  name: LeaseAccelerator Events API
  phrasing_intents:
  - id: GetEventsforDeal
    intent: Get events for a lease deal
    question: What events have happened on a lease deal?
  - id: GetParticipantsForDealArtifacts
    intent: Get participants on a deal's artifacts
    question: Who are the participants on a lease deal's artifacts?
  - id: RecordAssetEvent
    intent: Record an event on an asset
    question: How do I record an event on an asset in a lease?
  - id: RecordEvent
    intent: Record an event on a lease
    question: How do I record a lease event like a payment adjustment?
  - id: RollbackEvent
    intent: Undo a recorded lease event
    question: Can I undo an event I already recorded on a lease?
  phrasing_ops: 5
  slug: leaseaccelerator-events-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Financials API from LeaseAccelerator — 6 operation(s) for financials.
  name: LeaseAccelerator Financials API
  phrasing_intents:
  - id: ImportDisbursements
    intent: Import a batch of disbursements
    question: How do I load a batch of disbursement payments into LeaseAccelerator?
  - id: ImportExchangeRates
    intent: Import foreign exchange rates
    question: How do I load FX rates for lease accounting?
  - id: ImportInvoicedExpenses
    intent: Import invoiced amounts for paid expenses
    question: How do I import the actual paid amounts for other related expenses?
  - id: ImportLesseeRates
    intent: Import lessee rates
    question: How do I load lessee rates such as IBR, equity or debt into LeaseAccelerator?
  - id: ImportPaidExpenses
    intent: Import paid amounts for other related expenses
    question: How do I record paid amounts for approved Other Related Expenses?
  - id: ImportPaymentAdjustments
    intent: Import payment schedule adjustments
    question: How do I import new payment schedules during a lease term?
  phrasing_ops: 6
  slug: leaseaccelerator-financials-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Portfolio API from LeaseAccelerator — 6 operation(s) for portfolio.
  name: LeaseAccelerator Portfolio API
  phrasing_intents:
  - id: BulkParticipantUpdate
    intent: Update participants on active leases
    question: How do I change the participant on several active leases at once?
  - id: ImportAssets
    intent: Refresh asset details for one deal
    question: How do I refresh the asset-level details for a single deal?
  - id: ImportDeals
    intent: Import lease schedules and assets
    question: How do I import lease schedules and asset details into LeaseAccelerator in one go?
  - id: ImportantClassifyDeals
    intent: Import leases and classify them
    question: How do I import leases and have them classified automatically?
  - id: ModifyDealImport
    intent: Modify a lease schedule
    question: How do I modify a lease schedule without re-importing everything?
  - id: UpdateAssets
    intent: Update asset details
    question: How do I update asset details for a deal?
  phrasing_ops: 6
  slug: leaseaccelerator-portfolio-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Process Status API from LeaseAccelerator — 4 operation(s) for process status.
  name: LeaseAccelerator Process Status API
  phrasing_intents:
  - id: GetBookingStatus
    intent: Check the status of booking tasks
    question: Are the lease booking tasks finished?
  - id: GetLatestClose
    intent: Get the most recent month-end close date
    question: When was the last month-end close?
  - id: GetReportableStatus
    intent: Check if it is safe to run a report
    question: Is sweeping finished so I can run a report?
  - id: GetSweepingStatus
    intent: Check the status of sweeping tasks
    question: Are the lease sweeping tasks done?
  phrasing_ops: 4
  slug: leaseaccelerator-process-status-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Reference Data API from LeaseAccelerator — 8 operation(s) for reference data.
  name: LeaseAccelerator Reference Data API
  phrasing_intents:
  - id: AddUpdateAddress
    intent: Add or update an address
    question: How do I add a new workplace address or update an existing one?
  - id: AddUpdateCompany
    intent: Add or update a company
    question: How do I add a new company to the leasing program?
  - id: AddUpdateCostCenters
    intent: Add or update cost centers
    question: How do I add a new cost center or update an existing one?
  - id: AddUpdatePerson
    intent: Add or update a person
    question: How do I add a new person to the leasing program?
  - id: DefineReferenceData
    intent: Define reference data
    question: How do I define reference data for the leasing program?
  - id: ImportAddresses
    intent: Import addresses
    question: How do I bulk import addresses from a file?
  - id: ImportCompanies
    intent: Import companies
    question: How do I bulk import companies?
  - id: ImportPeople
    intent: Import people
    question: How do I bulk import people?
  phrasing_ops: 8
  slug: leaseaccelerator-reference-data-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Reporting API from LeaseAccelerator — 4 operation(s) for reporting.
  name: LeaseAccelerator Reporting API
  phrasing_intents:
  - id: Generate
    intent: Generate a report or document synchronously
    question: How do I generate a report and get it back right away?
  - id: GenerateAsynch
    intent: Start report generation and return a request id
    question: Can I kick off a report generation and get a request id back right away?
  - id: GetReportStatus
    intent: Check the status of an asynchronous report
    question: Has my report finished generating yet?
  - id: GetReportFile
    intent: Download a generated report file
    question: How do I download the file of a report that finished generating?
  phrasing_ops: 4
  slug: leaseaccelerator-reporting-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The Search API from LeaseAccelerator — 3 operation(s) for search.
  name: LeaseAccelerator Search API
  phrasing_intents:
  - id: FindAssets
    intent: Find lease assets
    question: How do I find lease assets matching certain criteria?
  - id: FindContacts
    intent: Find contact information
    question: How do I look up a contact's details by criteria?
  - id: FindDeals
    intent: Find lease deals
    question: How do I find lease deals that match certain criteria?
  phrasing_ops: 3
  slug: leaseaccelerator-search-api
- baseURL: https://www.leaseaccelerator.com/lease_accelerator/api/LeaseAccelerator
  baseurl_source: declared
  description: The User Provisioning API from LeaseAccelerator — 3 operation(s) for user provisioning.
  name: LeaseAccelerator User Provisioning API
  phrasing_intents:
  - id: FederateUser
    intent: Provision a user with SSO credentials
    question: How do I provision a new user in LeaseAccelerator through SSO?
  - id: RevokeUser
    intent: Revoke a user's SSO credentials
    question: How do I revoke a user's SSO credentials in LeaseAccelerator?
  - id: UpdateUser
    intent: Update a user's SSO credentials
    question: How do I change a user's privileges in LeaseAccelerator through SSO?
  phrasing_ops: 3
  slug: leaseaccelerator-user-provisioning-api
artifact_total: 28
collections:
- collection_type: open
  name: LeaseAccelerator Documents API
  slug: open-leaseaccelerator-documents-api
- collection_type: open
  name: LeaseAccelerator Documents Events API
  slug: open-leaseaccelerator-events-api
- collection_type: open
  name: LeaseAccelerator Documents Financials API
  slug: open-leaseaccelerator-financials-api
- collection_type: open
  name: LeaseAccelerator Documents Portfolio API
  slug: open-leaseaccelerator-portfolio-api
- collection_type: open
  name: LeaseAccelerator Documents Process Status API
  slug: open-leaseaccelerator-process-status-api
- collection_type: open
  name: LeaseAccelerator Documents Reference Data API
  slug: open-leaseaccelerator-reference-data-api
- collection_type: open
  name: LeaseAccelerator Documents Reporting API
  slug: open-leaseaccelerator-reporting-api
- collection_type: open
  name: LeaseAccelerator Documents Search API
  slug: open-leaseaccelerator-search-api
- collection_type: open
  name: LeaseAccelerator Documents User Provisioning API
  slug: open-leaseaccelerator-user-provisioning-api
common:
- group: commercial
  href: https://artifacts.apis.io/leaseaccelerator/plans/leaseaccelerator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leaseaccelerator-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/leaseaccelerator/capabilities/leaseaccelerator-capability-edges.yml
  title: LeaseAccelerator Business Capability Map
  type: CapabilityMap
  url: capabilities/leaseaccelerator-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leaseaccelerator/overlays/leaseaccelerator-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leaseaccelerator-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/leaseaccelerator/security/leaseaccelerator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaseaccelerator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insightsoftware.com/leaseaccelerator/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs-leaseaccelerator.insightsoftware.com/hc/en-us/
- group: docs
  title: ''
  type: Documentation
  url: https://docs-leaseaccelerator.insightsoftware.com/hc/en-us/
- group: docs
  title: ''
  type: APIReference
  url: https://docs-leaseaccelerator.insightsoftware.com/hc/en-us/articles/33895853166093-API-Methods
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-leaseaccelerator.insightsoftware.com/hc/en-us/articles/33895814655245-Application-Programming-Interface-API-for-Developers
- group: operate
  title: ''
  type: Support
  url: https://help.insightsoftware.com/s/
- group: company
  title: ''
  type: Blog
  url: https://insightsoftware.com/resources/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://insightsoftware.com/blog/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://insightsoftware.com/request-a-price/
- group: start
  title: ''
  type: SignUp
  url: https://insightsoftware.com/demo/leaseaccelerator/
- group: start
  title: ''
  type: Login
  url: https://www.leaseaccelerator.com/lease_accelerator/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insightsoftware.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insightsoftware.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.insightsoftware.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.insightsoftware.com/
- group: auth
  href: https://artifacts.apis.io/leaseaccelerator/security/leaseaccelerator-trust-center.yml
  title: ''
  type: Compliance
  url: security/leaseaccelerator-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leaseaccelerator/authentication/leaseaccelerator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leaseaccelerator-authentication.yml
- group: design
  href: https://artifacts.apis.io/leaseaccelerator/conventions/leaseaccelerator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leaseaccelerator-conventions.yml
- group: design
  href: https://artifacts.apis.io/leaseaccelerator/conventions/leaseaccelerator-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/leaseaccelerator-conventions.yml
- group: design
  href: https://artifacts.apis.io/leaseaccelerator/errors/leaseaccelerator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leaseaccelerator-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leaseaccelerator/lifecycle/leaseaccelerator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leaseaccelerator-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/leaseaccelerator/lifecycle/leaseaccelerator-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/leaseaccelerator-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/leaseaccelerator/changelog/leaseaccelerator-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leaseaccelerator-changelog.yml
- group: design
  href: https://artifacts.apis.io/leaseaccelerator/conformance/leaseaccelerator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leaseaccelerator-conformance.yml
- group: design
  href: https://artifacts.apis.io/leaseaccelerator/data-model/leaseaccelerator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leaseaccelerator-data-model.yml
- group: build
  href: https://artifacts.apis.io/leaseaccelerator/packages/leaseaccelerator-packages.yml
  title: ''
  type: Packages
  url: packages/leaseaccelerator-packages.yml
- group: agent
  href: https://artifacts.apis.io/leaseaccelerator/well-known/leaseaccelerator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leaseaccelerator-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leaseaccelerator/mcp/leaseaccelerator-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leaseaccelerator-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leaseaccelerator/llms/leaseaccelerator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaseaccelerator-llms.txt
- group: agent
  href: https://artifacts.apis.io/leaseaccelerator/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/leaseaccelerator/compliance/leaseaccelerator-compliance.yml
  title: ''
  type: Attestations
  url: compliance/leaseaccelerator-compliance.yml
created: '2026-07-17'
description: LeaseAccelerator is an enterprise lease lifecycle automation platform for equipment and real estate leases, now part of insightsoftware. It combines lease accounting, lease administration, and asset lifecycle intelligence in a single purpose-built platform, automating compliance with ASC 842, IFRS 16, and GASB 87 through a full lease sub-ledger that protects the general ledger, automated classification and booking, roll-forward analytics with drill-down transparency, and deep ERP integrations. The platform exposes a SAML2-secured API that combines REST-addressed operations with XML Remote Procedure Call payloads, covering portfolio and deal import, asset and event recording, master and reference data synchronization, disbursements and FX rates, report generation and retrieval, search across deals, assets and contacts, and Single Sign-On user provisioning.
finops:
- has_sources: true
  method: derived
  name: LeaseAccelerator Finops
  primary_unit: ''
  service_category: ''
  slug: leaseaccelerator-finops
  template: true
image: https://insightsoftware.com/wp-content/uploads/2025/12/img_LeaseAccelerator_feat.png
layout: provider
modified: '2026-07-19'
name: LeaseAccelerator
nav: Providers
network: true
overview: 'LeaseAccelerator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Documents API, Events API, Financials API, and 6 more. Tagged areas include Company, Lease Accounting, Lease Administration, Financial Reporting, and Enterprise Software.


  The LeaseAccelerator catalog on APIs.io includes 1 Spectral governance ruleset.


  LeaseAccelerator''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: LeaseAccelerator Plans Pricing
  plan_count: 0
  slug: leaseaccelerator-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: LeaseAccelerator API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: leaseaccelerator-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 51.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leaseaccelerator/leaseaccelerator-2026-07-25T224805.png
security:
- kind: authentication
  name: LeaseAccelerator Authentication
  slug: leaseaccelerator-authentication
  summary_line: saml2/session-token · 1 scheme
- kind: domain-security
  name: LeaseAccelerator Domain Security
  slug: leaseaccelerator-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: LeaseAccelerator Trust Center
  slug: leaseaccelerator-trust-center
  summary_line: SOC 2 Type 2, SOC 1 Type 2, ISO 27001, ISO 9001
skill_count: 4
skills:
- name: leaseaccelerator-generate-and-retrieve-reports
  slug: leaseaccelerator-generate-and-retrieve-reports
  url: https://artifacts.apis.io/leaseaccelerator/skills/leaseaccelerator-generate-and-retrieve-reports.md
- name: leaseaccelerator-import-lease-portfolio
  slug: leaseaccelerator-import-lease-portfolio
  url: https://artifacts.apis.io/leaseaccelerator/skills/leaseaccelerator-import-lease-portfolio.md
- name: leaseaccelerator-record-lease-events
  slug: leaseaccelerator-record-lease-events
  url: https://artifacts.apis.io/leaseaccelerator/skills/leaseaccelerator-record-lease-events.md
- name: leaseaccelerator-sync-reference-data
  slug: leaseaccelerator-sync-reference-data
  url: https://artifacts.apis.io/leaseaccelerator/skills/leaseaccelerator-sync-reference-data.md
slug: leaseaccelerator
tags:
- Company
- Lease Accounting
- Lease Administration
- Financial Reporting
- Enterprise Software
- Accounting
- Real Estate
- Asset Management
- ERP Integration
- Compliance
website: https://insightsoftware.com/leaseaccelerator/
---
