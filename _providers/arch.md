---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Arch Agentic Access
  operation_count: 52
  slug: arch-agentic-access
  summary_line: 52 operations · 18 acting
api_count: 1
apis:
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The Accounts API from Arch — 2 operation(s) for accounts.
  name: Arch Accounts API
  slug: arch-accounts-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Interact with Arch objects representing financial updates
  name: Arch Activities API
  slug: arch-activities-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The Addepar API from Arch — 1 operation(s) for addepar.
  name: Arch Addepar API
  slug: arch-addepar-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The Authentication API from Arch — 1 operation(s) for authentication.
  name: Arch Authentication API
  slug: arch-authentication-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Read and write data relating to money inflow / outflow
  name: Arch Cash Flows API
  slug: arch-cash-flows-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Reference info about firms.
  name: Arch Firms API
  slug: arch-firms-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Read holding data and push new investments.
  name: Arch Holdings API
  slug: arch-holdings-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Read from and create new investing entities
  name: Arch Investing Entities API
  slug: arch-investing-entities-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Read from and create new issuing entities
  name: Arch Issuing Entities API
  slug: arch-issuing-entities-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Fetch data relating to the underling investments made by your own investments
  name: Arch Lookthroughs API
  slug: arch-lookthroughs-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: Get data on individual investment offering opportunities offered by your holdings
  name: Arch Offerings API
  slug: arch-offerings-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The Tasks API from Arch — 6 operation(s) for tasks.
  name: Arch Tasks API
  slug: arch-tasks-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The Tax Documents API from Arch — 4 operation(s) for tax documents.
  name: Arch Tax Documents API
  slug: arch-tax-documents-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The User Roles API from Arch — 1 operation(s) for user roles.
  name: Arch User Roles API
  slug: arch-user-roles-api
- baseURL: https://arch.co/client-api/v0
  baseurl_source: declared
  description: The Users API from Arch — 2 operation(s) for users.
  name: Arch Users API
  slug: arch-users-api
artifact_total: 74
collections:
- collection_type: open
  name: Arch Client Accounts API
  slug: open-arch-accounts-api
- collection_type: open
  name: Arch Client Accounts Activities API
  slug: open-arch-activities-api
- collection_type: open
  name: Arch Client Accounts Addepar API
  slug: open-arch-addepar-api
- collection_type: open
  name: Arch Client Accounts Authentication API
  slug: open-arch-authentication-api
- collection_type: open
  name: Arch Client Accounts Cash Flows API
  slug: open-arch-cash-flows-api
- collection_type: open
  name: Arch Client Accounts Firms API
  slug: open-arch-firms-api
- collection_type: open
  name: Arch Client Accounts Holdings API
  slug: open-arch-holdings-api
- collection_type: open
  name: Arch Client Accounts Investing Entities API
  slug: open-arch-investing-entities-api
- collection_type: open
  name: Arch Client Accounts Issuing Entities API
  slug: open-arch-issuing-entities-api
- collection_type: open
  name: Arch Client Accounts Lookthroughs API
  slug: open-arch-lookthroughs-api
- collection_type: open
  name: Arch Client Accounts Offerings API
  slug: open-arch-offerings-api
- collection_type: open
  name: Arch Client Accounts Tasks API
  slug: open-arch-tasks-api
- collection_type: open
  name: Arch Client Accounts Tax Documents API
  slug: open-arch-tax-documents-api
- collection_type: open
  name: Arch Client Accounts User Roles API
  slug: open-arch-user-roles-api
- collection_type: open
  name: Arch Client Accounts Users API
  slug: open-arch-users-api
common:
- group: design
  href: https://artifacts.apis.io/arch/rules/arch-rules.yml
  title: ''
  type: Spectral
  url: rules/arch-rules.yml
- group: design
  href: https://artifacts.apis.io/arch/json-ld/arch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arch-context.jsonld
- group: design
  href: https://artifacts.apis.io/arch/vocabulary/arch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arch-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/arch/lifecycle/arch-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arch-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/arch/hosts/arch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arch-hosts.yml
- group: other
  href: https://artifacts.apis.io/arch/vendors/arch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arch-vendors.yml
- group: build
  href: https://artifacts.apis.io/arch/packages/arch-packages.yml
  title: ''
  type: SDKs
  url: packages/arch-packages.yml
- group: build
  href: https://artifacts.apis.io/arch/packages/arch-packages.yml
  title: ''
  type: Packages
  url: packages/arch-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://arch.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://arch.com/newsroom
- group: operate
  href: https://artifacts.apis.io/arch/rate-limits/arch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arch-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/arch/security/arch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arch/agentic-access/arch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arch/authentication/arch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arch-authentication.yml
- group: design
  href: https://artifacts.apis.io/arch/lifecycle/arch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arch/conformance/arch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arch/mcp/arch-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arch-mcp.yml
- group: other
  href: https://artifacts.apis.io/arch/overlays/arch-client-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arch-client-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/arch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/arch/security/arch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arch-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://arch.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arch.co/client-api/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://arch.co/client-api/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://arch.co/client-api/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://arch.co/client-api/api-docs/
- group: operate
  title: ''
  type: Support
  url: https://archlabs.com/contact.html
- group: start
  title: ''
  type: SignUp
  url: https://archlabs.com/portal
- group: start
  title: ''
  type: Login
  url: https://archlabs.com/portal/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arch.co/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arch.co/legal.html#privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://arch.co/legal.html#gdpr-compliance-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://arch-group.gitlab.io/status-page/
- group: commercial
  href: https://artifacts.apis.io/arch/terms/arch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arch/privacy/arch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arch/compliance/arch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arch-compliance.yml
- group: other
  href: https://artifacts.apis.io/arch/eligibility/arch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arch/ai-preferences/arch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arch/data-license/arch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arch-data-license.yml
created: '2026-07-17'
description: Arch (Arch Labs, Inc.) is the digital administration platform for private markets and alternative investments. It aggregates statements, capital calls, tax documents, and data from hundreds of funds and sources into one secure portal, then uses automation and AI to extract data, summarize documents, surface insights, and coordinate workflows for limited partners, advisors, accountants, family offices, and fund service providers. The Arch Client API is a JSON HTTP REST API that lets customers programmatically access holdings, cash flows, investing/issuing entities, activities, tasks, files, and tax documents on the platform, authenticating with client-credential JWT bearer tokens. Founded in 2018, Arch is backed by Oak HC/FT, Menlo Ventures, Craft Ventures, Uncork Capital, Citi Ventures, and others.
image: https://archlabs.com/images/arch-logo.svg
json_schemas:
- name: Account
  property_count: 5
  slug: arch-account
- name: ActivityFileList
  property_count: 2
  slug: arch-activity-file-list
- name: ActivityList
  property_count: 5
  slug: arch-activity-list
- name: Activity
  property_count: 38
  slug: arch-activity
- name: AddeparExportResult
  property_count: 3
  slug: arch-addepar-export-result
- name: CashFlowList
  property_count: 5
  slug: arch-cash-flow-list
- name: CashFlow
  property_count: 17
  slug: arch-cash-flow
- name: Comment
  property_count: 6
  slug: arch-comment
- name: File
  property_count: 7
  slug: arch-file
- name: FirmList
  property_count: 5
  slug: arch-firm-list
- name: Firm
  property_count: 4
  slug: arch-firm
- name: HoldingList
  property_count: 6
  slug: arch-holding-list
- name: Holding
  property_count: 32
  slug: arch-holding
- name: InvestingEntityList
  property_count: 3
  slug: arch-investing-entity-list
- name: InvestingEntity
  property_count: 20
  slug: arch-investing-entity
- name: InvestmentTypeEnum
  property_count: 0
  slug: arch-investment-type-enum
- name: IssuingEntityList
  property_count: 5
  slug: arch-issuing-entity-list
- name: IssuingEntity
  property_count: 14
  slug: arch-issuing-entity
- name: Lookthrough
  property_count: 9
  slug: arch-lookthrough
- name: NewCashFlow
  property_count: 7
  slug: arch-new-cash-flow
- name: NewHolding
  property_count: 7
  slug: arch-new-holding
- name: NewInvestingEntity
  property_count: 14
  slug: arch-new-investing-entity
- name: OfferingPage
  property_count: 5
  slug: arch-offering-page
- name: Offering
  property_count: 5
  slug: arch-offering
- name: RequestUserRole
  property_count: 3
  slug: arch-request-user-role
- name: TaskList
  property_count: 5
  slug: arch-task-list
- name: Task
  property_count: 16
  slug: arch-task
- name: TaxDocFileList
  property_count: 2
  slug: arch-tax-doc-file-list
- name: TaxDocumentList
  property_count: 5
  slug: arch-tax-document-list
- name: TaxDocument
  property_count: 15
  slug: arch-tax-document
- name: TaxDocumentTypeEnum
  property_count: 0
  slug: arch-tax-document-type-enum
- name: TransferInfoInput
  property_count: 3
  slug: arch-transfer-info-input
- name: UserRoleList
  property_count: 5
  slug: arch-user-role-list
- name: User
  property_count: 7
  slug: arch-user
jsonld:
- class_count: 65
  name: Arch Context
  property_count: 187
  slug: arch-context
layout: provider
modified: '2026-07-18'
name: Arch
nav: Providers
network: true
overview: 'Arch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Activities API, Addepar API, and 12 more. Tagged areas include Company, Private Markets, Alternative Investments, Fintech, and Wealth Management.


  The Arch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arch''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, and 32 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 1
  name: Arch Rate Limits
  slug: arch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Arch API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 7
  slug: arch-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.87
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 65.7
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arch/arch-2026-07-25T201014.png
security:
- kind: authentication
  name: Arch Authentication
  slug: arch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Arch Domain Security
  slug: arch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Arch Trust Center
  slug: arch-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: add-a-holding-and-upload-its-statement
  slug: arch-add-holding-and-upload-statement
  url: https://artifacts.apis.io/arch/skills/arch-add-holding-and-upload-statement.md
- name: authenticate-and-pull-private-market-investment-data
  slug: arch-authenticate-and-pull-investments
  url: https://artifacts.apis.io/arch/skills/arch-authenticate-and-pull-investments.md
- name: triage-tasks-and-retrieve-tax-documents
  slug: arch-triage-tasks-and-tax-documents
  url: https://artifacts.apis.io/arch/skills/arch-triage-tasks-and-tax-documents.md
slug: arch
tags:
- Company
- Private Markets
- Alternative Investments
- Fintech
- Wealth Management
- Investment Administration
- Portfolio Management
- Documents
website: https://arch.com/
---
