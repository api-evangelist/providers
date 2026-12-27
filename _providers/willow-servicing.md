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
  - sandbox
  trial: false
  try_now: false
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Willow Servicing Agentic Access
  operation_count: 44
  slug: willow-servicing-agentic-access
  summary_line: 44 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Borrower ACH Details endpoint is included in your API key scopes.'
  name: Willow Servicing Borrower ACH Details API
  slug: willow-servicing-borrower-ach-details-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Construction to Permanent endpoint is included in your API key scopes.'
  name: Willow Servicing Construction to Permanent Modification API
  slug: willow-servicing-construction-to-permanent-modification-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Custom Templates endpoint is included in your API key scopes. ## Overview List the custom document templates configured for your company, and generate documents from a temp'
  name: Willow Servicing Custom Templates API
  slug: willow-servicing-custom-templates-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Data Export endpoint is included in your API key scopes. ## Overview A syncable, self-describing copy of your Willow data. Page through `/data-export` with cursor-based pag'
  name: Willow Servicing Data Export API
  slug: willow-servicing-data-export-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Escrow Disbursements endpoint is included in your API key scopes.'
  name: Willow Servicing Escrow Disbursements API
  slug: willow-servicing-escrow-disbursements-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Escrow Payments endpoint is included in your API key scopes.'
  name: Willow Servicing Escrow Payments API
  slug: willow-servicing-escrow-payments-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Escrow Settings endpoint is included in your API key scopes.'
  name: Willow Servicing Escrow Settings API
  slug: willow-servicing-escrow-settings-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Jobs endpoint is included in your API key scopes. ## Overview Bulk requests such as POST /customTemplates/{templateId}/jobs and POST /notes/jobs run in the background and r'
  name: Willow Servicing Jobs API
  slug: willow-servicing-jobs-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loan Documents endpoint is included in your API key scopes.'
  name: Willow Servicing Loan Documents API
  slug: willow-servicing-loan-documents-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loan Fees endpoint is included in your API key scopes.'
  name: Willow Servicing Loan Fees API
  slug: willow-servicing-loan-fees-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loan Notes endpoint is included in your API key scopes. ## Overview Read and add notes on a single loan, or add notes to many loans at once with POST /notes/jobs, which run'
  name: Willow Servicing Loan Notes API
  slug: willow-servicing-loan-notes-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Point of Contact endpoint is included in your API key scopes.'
  name: Willow Servicing Loan Point of Contact API
  slug: willow-servicing-loan-point-of-contact-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loan Point of Contact endpoint is included in your API key scopes.'
  name: Willow Servicing Loan Point of Contact Specialist API
  slug: willow-servicing-loan-point-of-contact-specialist-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loans endpoint is included in your API key scopes.'
  name: Willow Servicing Loan Updates API
  slug: willow-servicing-loan-updates-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loans endpoint is included in your API key scopes.'
  name: Willow Servicing Loans API
  slug: willow-servicing-loans-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Remittance Settings endpoint is included in your API key scopes.'
  name: Willow Servicing Remittance Settings API
  slug: willow-servicing-remittance-settings-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: The Subsidy Settings API from Willow Servicing, for subsidy settings.
  name: Willow Servicing Subsidy Settings API
  slug: willow-servicing-subsidy-settings-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Transactions endpoint is included in your API key scopes.'
  name: Willow Servicing Transactions API
  slug: willow-servicing-transactions-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Loan Transfers endpoint is included in your API key scopes. ## Overview Use this endpoint to initiate a transfer for a loan. Note: We only support transferring one loan at '
  name: Willow Servicing Transfers API
  slug: willow-servicing-transfers-api
- baseURL: https://api.willowservicing.com/v1/
  baseurl_source: declared
  description: '## Prerequisites Ensure the Workflow Definitions endpoint is included in your API key scopes. *Note: This workflow definitions endpoints are currently in early access. They are subject to change.*'
  name: Willow Servicing Workflow Definitions API
  slug: willow-servicing-workflow-definitions-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/willow-servicing/agentic-access/willow-servicing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/willow-servicing-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/rules/willow-servicing-rules.yml
  title: ''
  type: Spectral
  url: rules/willow-servicing-rules.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/json-ld/willow-servicing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/willow-servicing-context.jsonld
- group: design
  href: https://artifacts.apis.io/willow-servicing/vocabulary/willow-servicing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/willow-servicing-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/willow-servicing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/data-model/willow-servicing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/willow-servicing-data-model.yml
- group: operate
  href: https://artifacts.apis.io/willow-servicing/changelog/willow-servicing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/willow-servicing-changelog.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/conventions/willow-servicing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/willow-servicing-conventions.yml
- group: start
  href: https://artifacts.apis.io/willow-servicing/sandbox/willow-servicing-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/willow-servicing-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/willow-servicing/lifecycle/willow-servicing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/willow-servicing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/lifecycle/willow-servicing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/willow-servicing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/errors/willow-servicing-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/willow-servicing-error-codes.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/errors/willow-servicing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/willow-servicing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/willow-servicing/conformance/willow-servicing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/willow-servicing-conformance.yml
- group: other
  href: https://artifacts.apis.io/willow-servicing/overlays/willow-servicing-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/willow-servicing-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/willow-servicing/llms/willow-servicing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/willow-servicing-llms.txt
- group: agent
  href: https://artifacts.apis.io/willow-servicing/well-known/willow-servicing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/willow-servicing-well-known.yml
- group: other
  href: https://artifacts.apis.io/willow-servicing/hosts/willow-servicing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/willow-servicing-hosts.yml
- group: other
  href: https://artifacts.apis.io/willow-servicing/vendors/willow-servicing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/willow-servicing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/willow-servicing/authentication/willow-servicing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/willow-servicing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/willow-servicing/security/willow-servicing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/willow-servicing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.willowservicing.com/
- group: company
  title: ''
  type: About
  url: https://www.willowservicing.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.willowservicing.com/resource-center
- group: operate
  title: ''
  type: FAQ
  url: https://www.willowservicing.com/faq
- group: start
  title: ''
  type: Login
  url: https://app.willowservicing.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.willowservicing.com/demo
- group: company
  title: ''
  type: Careers
  url: https://www.willowservicing.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.willowservicing.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.willowservicing.com/privacy
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-25'
description: Willow Servicing (LMCA, Inc dba Willow Servicing) builds configurable, automated, cloud-based mortgage servicing software for residential, business purpose and home equity loans. Founded in 2021, its platform covers post-closing automation for selling and transferring loans to investors and portfolio loan servicing with automated servicing logic, notifications and a mobile-first borrower portal; it states SOC 2 Type II compliance. It publishes a REST API (Willow API) documented at api-docs.willowservicing.com with an OpenAPI 3.1 contract.
image: https://static.wixstatic.com/media/a481fd_0c4a6648f39d448caaad947b9ff38516%7Emv2.png/v1/fit/w_2500,h_1330,al_c/a481fd_0c4a6648f39d448caaad947b9ff38516%7Emv2.png
json_schemas:
- name: instantDateString
  property_count: 0
  slug: willow-servicing-instant-date-string
- name: plainDateStringInputAtMostThreeDaysInFuture
  property_count: 0
  slug: willow-servicing-plain-date-string-input-at-most-three-days-in-future
- name: plainDateStringInputFirstOfMonth
  property_count: 0
  slug: willow-servicing-plain-date-string-input-first-of-month
- name: plainDateStringInput
  property_count: 0
  slug: willow-servicing-plain-date-string-input
- name: plainDateString
  property_count: 0
  slug: willow-servicing-plain-date-string
- name: stateAbbreviation
  property_count: 0
  slug: willow-servicing-state-abbreviation
jsonld:
- class_count: 15
  name: Willow Servicing Context
  property_count: 14
  slug: willow-servicing-context
layout: provider
modified: '2026-12-25'
name: Willow Servicing
nav: Providers
network: true
overview: 'Willow Servicing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Borrower ACH Details API, Construction to Permanent Modification API, Custom Templates API, and 17 more. Tagged areas include Company, Mortgage Servicing, Loan Servicing, Fintech, and Mortgage.


  The Willow Servicing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Willow Servicing''s developer surface includes changelog, sandbox, authentication, engineering blog, FAQ, and 26 more developer resources.'
plans:
- name: Willow Servicing Plans Pricing
  plan_count: 0
  slug: willow-servicing-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Willow Servicing Rate Limits
  slug: willow-servicing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Willow Servicing API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: willow-servicing-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Willow Servicing Authentication
  slug: willow-servicing-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Willow Servicing Domain Security
  slug: willow-servicing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: willow-servicing-board-loan
  slug: willow-servicing-board-loan
  url: https://artifacts.apis.io/willow-servicing/skills/willow-servicing-board-loan.md
- name: willow-servicing-bulk-jobs-and-export
  slug: willow-servicing-bulk-jobs-and-export
  url: https://artifacts.apis.io/willow-servicing/skills/willow-servicing-bulk-jobs-and-export.md
- name: willow-servicing-loan-fees
  slug: willow-servicing-loan-fees
  url: https://artifacts.apis.io/willow-servicing/skills/willow-servicing-loan-fees.md
- name: willow-servicing-transfer-loan
  slug: willow-servicing-transfer-loan
  url: https://artifacts.apis.io/willow-servicing/skills/willow-servicing-transfer-loan.md
slug: willow-servicing
tags:
- Company
- Mortgage Servicing
- Loan Servicing
- Fintech
- Mortgage
- Lending
- Software-as-a-Service
website: https://www.willowservicing.com/
---
