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
  - rate-limits
  - security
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 172
  human_in_the_loop: 4
  name: ERGO NEXT Insurance Agentic Access
  operation_count: 341
  slug: next-insurance-agentic-access
  summary_line: 341 operations · 172 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Conceptual GraphQL schema for the ERGO NEXT Insurance (formerly NEXT Insurance) NEXT Connect embedded insurance platform.
  name: ERGO NEXT Insurance GraphQL
  slug: graphql
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Addresses API from ERGO NEXT Insurance, for addresses.
  name: ERGO NEXT Insurance Addresses API
  slug: next-insurance-addresses-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Agencies API from ERGO NEXT Insurance, for agencies.
  name: ERGO NEXT Insurance Agencies API
  slug: next-insurance-agencies-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Bank Accounts API from ERGO NEXT Insurance, for bank accounts.
  name: ERGO NEXT Insurance Bank Accounts API
  slug: next-insurance-bank-accounts-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Benefits API from ERGO NEXT Insurance, for benefits.
  name: ERGO NEXT Insurance Benefits API
  slug: next-insurance-benefits-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Communications API from ERGO NEXT Insurance, for communications.
  name: ERGO NEXT Insurance Communications API
  slug: next-insurance-communications-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Companies API from ERGO NEXT Insurance, for companies.
  name: ERGO NEXT Insurance Companies API
  slug: next-insurance-companies-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Company Benefits API from ERGO NEXT Insurance, for company benefits.
  name: ERGO NEXT Insurance Company Benefits API
  slug: next-insurance-company-benefits-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Company Groups API from ERGO NEXT Insurance, for company groups.
  name: ERGO NEXT Insurance Company Groups API
  slug: next-insurance-company-groups-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Company Provided Documents API from ERGO NEXT Insurance, for company provided documents.
  name: ERGO NEXT Insurance Company Provided Documents API
  slug: next-insurance-company-provided-documents-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Company Tax Elections API from ERGO NEXT Insurance, for company tax elections.
  name: ERGO NEXT Insurance Company Tax Elections API
  slug: next-insurance-company-tax-elections-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Company Tax Params API from ERGO NEXT Insurance, for company tax params.
  name: ERGO NEXT Insurance Company Tax Params API
  slug: next-insurance-company-tax-params-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Contractor Payments API from ERGO NEXT Insurance, for contractor payments.
  name: ERGO NEXT Insurance Contractor Payments API
  slug: next-insurance-contractor-payments-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Contractor Tax Statements API from ERGO NEXT Insurance, for contractor tax statements.
  name: ERGO NEXT Insurance Contractor Tax Statements API
  slug: next-insurance-contractor-tax-statements-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Contractors API from ERGO NEXT Insurance, for contractors.
  name: ERGO NEXT Insurance Contractors API
  slug: next-insurance-contractors-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Corrections API from ERGO NEXT Insurance, for corrections.
  name: ERGO NEXT Insurance Corrections API
  slug: next-insurance-corrections-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Documents API from ERGO NEXT Insurance, for documents.
  name: ERGO NEXT Insurance Documents API
  slug: next-insurance-documents-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Earning Codes API from ERGO NEXT Insurance, for earning codes.
  name: ERGO NEXT Insurance Earning Codes API
  slug: next-insurance-earning-codes-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Earning Rates API from ERGO NEXT Insurance, for earning rates.
  name: ERGO NEXT Insurance Earning Rates API
  slug: next-insurance-earning-rates-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Employee Tax Elections API from ERGO NEXT Insurance, for employee tax elections.
  name: ERGO NEXT Insurance Employee Tax Elections API
  slug: next-insurance-employee-tax-elections-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Employee Tax Params API from ERGO NEXT Insurance, for employee tax params.
  name: ERGO NEXT Insurance Employee Tax Params API
  slug: next-insurance-employee-tax-params-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Employee Tax Statement Overrides API from ERGO NEXT Insurance, for employee tax statement overrides.
  name: ERGO NEXT Insurance Employee Tax Statement Overrides API
  slug: next-insurance-employee-tax-statement-overrides-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Employee Tax Statements API from ERGO NEXT Insurance, for employee tax statements.
  name: ERGO NEXT Insurance Employee Tax Statements API
  slug: next-insurance-employee-tax-statements-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Employees API from ERGO NEXT Insurance, for employees.
  name: ERGO NEXT Insurance Employees API
  slug: next-insurance-employees-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Event Types API from ERGO NEXT Insurance, for event types.
  name: ERGO NEXT Insurance Event Types API
  slug: next-insurance-event-types-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The External Payrolls API from ERGO NEXT Insurance, for external payrolls.
  name: ERGO NEXT Insurance External Payrolls API
  slug: next-insurance-external-payrolls-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Filings API from ERGO NEXT Insurance, for filings.
  name: ERGO NEXT Insurance Filings API
  slug: next-insurance-filings-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Forms API from ERGO NEXT Insurance, for forms.
  name: ERGO NEXT Insurance Forms API
  slug: next-insurance-forms-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Fulfillments API from ERGO NEXT Insurance, for fulfillments.
  name: ERGO NEXT Insurance Fulfillments API
  slug: next-insurance-fulfillments-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Integrations API from ERGO NEXT Insurance, for integrations.
  name: ERGO NEXT Insurance Integrations API
  slug: next-insurance-integrations-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Logs API from ERGO NEXT Insurance, for logs.
  name: ERGO NEXT Insurance Logs API
  slug: next-insurance-logs-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Mailing Attempts API from ERGO NEXT Insurance, for mailing attempts.
  name: ERGO NEXT Insurance Mailing Attempts API
  slug: next-insurance-mailing-attempts-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Net Pay Splits API from ERGO NEXT Insurance, for net pay splits.
  name: ERGO NEXT Insurance Net Pay Splits API
  slug: next-insurance-net-pay-splits-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Notifications API from ERGO NEXT Insurance, for notifications.
  name: ERGO NEXT Insurance Notifications API
  slug: next-insurance-notifications-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Pay Schedules API from ERGO NEXT Insurance, for pay schedules.
  name: ERGO NEXT Insurance Pay Schedules API
  slug: next-insurance-pay-schedules-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Payment Attempts API from ERGO NEXT Insurance, for payment attempts.
  name: ERGO NEXT Insurance Payment Attempts API
  slug: next-insurance-payment-attempts-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Payments API from ERGO NEXT Insurance, for payments.
  name: ERGO NEXT Insurance Payments API
  slug: next-insurance-payments-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Payroll Items API from ERGO NEXT Insurance, for payroll items.
  name: ERGO NEXT Insurance Payroll Items API
  slug: next-insurance-payroll-items-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Payrolls API from ERGO NEXT Insurance, for payrolls.
  name: ERGO NEXT Insurance Payrolls API
  slug: next-insurance-payrolls-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Post Tax Deductions API from ERGO NEXT Insurance, for post tax deductions.
  name: ERGO NEXT Insurance Post Tax Deductions API
  slug: next-insurance-post-tax-deductions-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Report Runs API from ERGO NEXT Insurance, for report runs.
  name: ERGO NEXT Insurance Report Runs API
  slug: next-insurance-report-runs-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Requirements API from ERGO NEXT Insurance, for requirements.
  name: ERGO NEXT Insurance Requirements API
  slug: next-insurance-requirements-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Scopes API from ERGO NEXT Insurance, for scopes.
  name: ERGO NEXT Insurance Scopes API
  slug: next-insurance-scopes-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Setups API from ERGO NEXT Insurance, for setups.
  name: ERGO NEXT Insurance Setups API
  slug: next-insurance-setups-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Tax Packages API from ERGO NEXT Insurance, for tax packages.
  name: ERGO NEXT Insurance Tax Packages API
  slug: next-insurance-tax-packages-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Taxes API from ERGO NEXT Insurance, for taxes.
  name: ERGO NEXT Insurance Taxes API
  slug: next-insurance-taxes-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Time Off Balances API from ERGO NEXT Insurance, for time off balances.
  name: ERGO NEXT Insurance Time Off Balances API
  slug: next-insurance-time-off-balances-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Time Off Enrollments API from ERGO NEXT Insurance, for time off enrollments.
  name: ERGO NEXT Insurance Time Off Enrollments API
  slug: next-insurance-time-off-enrollments-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Time Off Entries API from ERGO NEXT Insurance, for time off entries.
  name: ERGO NEXT Insurance Time Off Entries API
  slug: next-insurance-time-off-entries-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Time Off Policies API from ERGO NEXT Insurance, for time off policies.
  name: ERGO NEXT Insurance Time Off Policies API
  slug: next-insurance-time-off-policies-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Tokens API from ERGO NEXT Insurance, for tokens.
  name: ERGO NEXT Insurance Tokens API
  slug: next-insurance-tokens-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Usage API from ERGO NEXT Insurance, for usage.
  name: ERGO NEXT Insurance Usage API
  slug: next-insurance-usage-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Users API from ERGO NEXT Insurance, for users.
  name: ERGO NEXT Insurance Users API
  slug: next-insurance-users-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Webhook Configs API from ERGO NEXT Insurance, for webhook configs.
  name: ERGO NEXT Insurance Webhook Configs API
  slug: next-insurance-webhook-configs-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Webhook Deliveries API from ERGO NEXT Insurance, for webhook deliveries.
  name: ERGO NEXT Insurance Webhook Deliveries API
  slug: next-insurance-webhook-deliveries-api
- baseURL: https://sandbox.checkhq.com
  baseurl_source: spec
  description: The Workplaces API from ERGO NEXT Insurance, for workplaces.
  name: ERGO NEXT Insurance Workplaces API
  slug: next-insurance-workplaces-api
artifact_total: 79
asyncapis:
- description: ''
  name: Next Insurance Webhooks
  slug: next-insurance-webhooks
common:
- group: other
  href: https://artifacts.apis.io/next-insurance/capabilities/next-insurance-capability-edges.yml
  title: ERGO NEXT Insurance Business Capability Map
  type: CapabilityMap
  url: capabilities/next-insurance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/next-insurance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/next-insurance/cli/next-insurance-cli.yml
  title: ''
  type: CLI
  url: cli/next-insurance-cli.yml
- group: agent
  href: https://artifacts.apis.io/next-insurance/agentic-access/next-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/next-insurance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/next-insurance/rate-limits/next-insurance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/next-insurance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/rules/next-insurance-rules.yml
  title: ''
  type: Spectral
  url: rules/next-insurance-rules.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/json-ld/next-insurance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/next-insurance-context.jsonld
- group: design
  href: https://artifacts.apis.io/next-insurance/vocabulary/next-insurance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/next-insurance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/asyncapi/next-insurance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/next-insurance-webhooks.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/data-model/next-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/next-insurance-data-model.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/conventions/next-insurance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/next-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/conventions/next-insurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/next-insurance-conventions.yml
- group: auth
  href: https://artifacts.apis.io/next-insurance/authentication/next-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/next-insurance-authentication.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/errors/next-insurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/next-insurance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/next-insurance/conformance/next-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/next-insurance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/next-insurance/llms/next-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/next-insurance-llms.txt
- group: other
  href: https://artifacts.apis.io/next-insurance/hosts/next-insurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/next-insurance-hosts.yml
- group: build
  href: https://artifacts.apis.io/next-insurance/integrations/next-insurance-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/next-insurance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/next-insurance/vendors/next-insurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/next-insurance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextinsurance.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextinsurance.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.checkhq.com/docs/employee-onboarding-api
- group: auth
  href: https://artifacts.apis.io/next-insurance/security/next-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/next-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextinsurance.com
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.nextinsurance.com/become-a-partner/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nextinsurance.com/help-center/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nextinsurance.com/newsroom/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.nextinsurance.com/newsroom/press-releases/
- group: company
  title: ''
  type: PressKit
  url: https://www.nextinsurance.com/newsroom/press-kit/
- group: company
  title: ''
  type: Blog
  url: https://www.nextinsurance.com/blog/
- group: other
  title: ''
  type: NextConnect
  url: https://www.nextinsurance.com/blog/announcing-next-connect/
- group: other
  title: ''
  type: Rebrand
  url: https://www.nextinsurance.com/blog/next-insurance-rebrands-as-ergo-next-insurance/
- group: other
  title: ''
  type: Acquisition
  url: https://www.nextinsurance.com/blog/ergo-successfully-finalizes-the-full-acquisition-of-next-insurance/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.ergo.com
- group: company
  title: ''
  type: Careers
  url: https://www.nextinsurance.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.nextinsurance.com/help-center/
- group: company
  title: ''
  type: PressEmail
  url: mailto:pr@nextinsurance.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/next-insurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/next-insurance/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nextinsurance
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/nextinsurance/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@nextinsurance
- group: build
  title: ''
  type: PartnerIntegration
  url: https://embedded.gusto.com/blog/next-insurance-workers-comp-via-gusto-embedded-payroll/
coverage:
  checked: '2026-12-10'
  detail: Public API documentation is not available; access is restricted to partners via a gated onboarding process.
  evidence:
  - status: 200
    url: https://www.nextinsurance.com/become-a-partner/
  reason: partner-login
  state: gated
created: '2026-05-25'
description: ERGO NEXT Insurance (formerly NEXT Insurance) is a Palo Alto, California technology-first Property & Casualty insurer focused on the specific needs of U.S. small and medium-sized business owners. Founded in 2016, the company offers fully digital commercial coverage including General Liability, Workers' Compensation, Business Owner's Policy (BOP), Professional Liability / Errors & Omissions, Commercial Property, Commercial Auto, Tools & Equipment, Employment Practices Liability, Product Liability, and Liquor Liability — serving more than 750,000 customers across 1,300+ professions. In March 2025 Munich Re signed a definitive agreement to acquire 100% of NEXT Insurance at a valuation of $2.6 billion; ERGO Group AG (Munich Re's primary insurance arm) closed the full acquisition on July 1, 2025 and on January 15, 2026 the company rebranded as ERGO NEXT Insurance, becoming Munich Re/ERGO's foothold in the U.S. SMB market. ERGO NEXT's partner-facing surface is NEXT Connect, an embedded
  insurance platform that lets payroll, point-of-sale, accounting, e-commerce, payments, banking, and fintech platforms quote and bind small-business coverage from within their own product through low-code components and API calls. NEXT Connect aggregates 15+ carriers (including ERGO NEXT itself, Travelers, Liberty Mutual, Chubb, CNA, The Hartford) and is documented in the wild through embedded-payroll partners such as Check, Gusto Embedded, Intuit QuickBooks, Square, LegalZoom, and Amazon Business Prime, but ERGO NEXT does not publish a public developer portal, OpenAPI specification, or self-serve SDKs — partner onboarding is gated through a partnerships team. The company also offers a pay-as-you-go Workers' Comp product that integrates with partner payroll runs so premium is calculated against actual per-cycle W-2 wages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/next-insurance.png
json_schemas:
- name: CompanyGroup
  property_count: 5
  slug: next-insurance-company-group
- name: EarningRate
  property_count: 9
  slug: next-insurance-earning-rate
- name: Log
  property_count: 13
  slug: next-insurance-log
- name: MailingAttempt
  property_count: 6
  slug: next-insurance-mailing-attempt
- name: Scope
  property_count: 2
  slug: next-insurance-scope
- name: TimeOffBalance
  property_count: 6
  slug: next-insurance-time-off-balance
- name: TimeOffEnrollment
  property_count: 7
  slug: next-insurance-time-off-enrollment
- name: TimeOffEntry
  property_count: 11
  slug: next-insurance-time-off-entry
- name: TimeOffPolicy
  property_count: 13
  slug: next-insurance-time-off-policy
- name: TokenEntity
  property_count: 2
  slug: next-insurance-token-entity
- name: Token
  property_count: 6
  slug: next-insurance-token
- name: User
  property_count: 6
  slug: next-insurance-user
jsonld:
- class_count: 13
  name: Next Insurance Context
  property_count: 59
  slug: next-insurance-context
layout: provider
modified: '2026-05-25'
name: ERGO NEXT Insurance
nav: Providers
network: true
overview: 'ERGO NEXT Insurance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Addresses API, Agencies API, Bank Accounts API, and 53 more. Tagged areas include Insurance, Property and Casualty, Commercial Insurance, Small Business, and Embedded Insurance.


  The ERGO NEXT Insurance catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ERGO NEXT Insurance''s developer surface includes CLI, authentication, getting-started guide, engineering blog, GitHub presence, YouTube channel, and 37 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 8
  name: ERGO NEXT Insurance Rate Limits
  slug: next-insurance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ERGO NEXT Insurance API Rules
  rule_count: 54
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 14
  slug: next-insurance-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.22
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 41.3
    discoverability: 57.1
    operational_transparency: 40.5
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 55
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/next-insurance/next-insurance-2026-08-07T185159.png
security:
- kind: authentication
  name: ERGO NEXT Insurance Authentication
  slug: next-insurance-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ERGO NEXT Insurance Domain Security
  slug: next-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: next-insurance-onboard-contractor
  slug: next-insurance-onboard-contractor
  url: https://artifacts.apis.io/next-insurance/skills/next-insurance-onboard-contractor.md
- name: next-insurance-payments-process
  slug: next-insurance-payments-process
  url: https://artifacts.apis.io/next-insurance/skills/next-insurance-payments-process.md
- name: next-insurance-payroll-create-and-approve
  slug: next-insurance-payroll-create-and-approve
  url: https://artifacts.apis.io/next-insurance/skills/next-insurance-payroll-create-and-approve.md
- name: next-insurance-webhook-delivery-management
  slug: next-insurance-webhook-delivery-management
  url: https://artifacts.apis.io/next-insurance/skills/next-insurance-webhook-delivery-management.md
slug: next-insurance
tags:
- Insurance
- Property and Casualty
- Commercial Insurance
- Small Business
- Embedded Insurance
- Workers Compensation
- General Liability
- Business Owners Policy
- Professional Liability
- Commercial Property
- Commercial Auto
- Underwriting
- Pay-as-you-go
- Munich Re
- ERGO
website: https://www.nextinsurance.com
---
