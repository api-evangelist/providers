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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Payments Canada Agentic Access
  operation_count: 11
  slug: payments-canada-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 8
apis:
- description: Sandbox APIs giving members access to test-data interactions with Lynx, Canada's high-value ISO 20022 real-time gross settlement system. Access is member-gated (contact your organization's Access Offi
  name: Lynx Sandbox API
  slug: lynx-sandbox-api
- description: APIs for the Automated Clearing Settlement System (ACSS), Canada's retail batch/ACH clearing rail. Access is member-gated via the developer portal.
  name: ACSS API
  slug: acss-api
- baseURL: https://api.payments.ca/rtr-sandbox
  baseurl_source: declared
  description: The application level heartbeat API from Payments Canada — 1 operation(s) for application level heartbeat.
  name: Payments Canada application level heartbeat API
  slug: payments-canada-application-level-heartbeat-api
- baseURL: https://api.payments.ca
  baseurl_source: contract
  description: Ccin Extract Resource
  name: Payments Canada Ccin Extract Resource API
  slug: payments-canada-ccin-extract-resource-api
- baseURL: https://api.payments.ca/fif-branch
  baseurl_source: contract
  description: Fif Branches Resource
  name: Payments Canada Fif Branches Resource API
  slug: payments-canada-fif-branches-resource-api
- baseURL: https://api.payments.ca/fif-extracts
  baseurl_source: contract
  description: Fif Extracts Resource
  name: Payments Canada Fif Extracts Resource API
  slug: payments-canada-fif-extracts-resource-api
- baseURL: https://api.payments.ca/rtr-sandbox
  baseurl_source: declared
  description: The Interest Report API from Payments Canada — 1 operation(s) for interest report.
  name: Payments Canada Interest Report API
  slug: payments-canada-interest-report-api
- baseURL: https://api.payments.ca
  baseurl_source: contract
  description: Master Extract Resource
  name: Payments Canada Master Extract Resource API
  slug: payments-canada-master-extract-resource-api
- baseURL: https://api.payments.ca/rtr-sandbox
  baseurl_source: declared
  description: The report API from Payments Canada — 1 operation(s) for report.
  name: Payments Canada Report API
  slug: payments-canada-report-api
- baseURL: https://api.payments.ca/rtr-sandbox
  baseurl_source: declared
  description: The single credit transfer API from Payments Canada — 1 operation(s) for single credit transfer.
  name: Payments Canada single credit transfer API
  slug: payments-canada-single-credit-transfer-api
- baseURL: https://api.payments.ca/rtr-sandbox
  baseurl_source: declared
  description: The single credit transfer status enquiry API from Payments Canada — 1 operation(s) for single credit transfer status enquiry.
  name: Payments Canada single credit transfer status enquiry API
  slug: payments-canada-single-credit-transfer-status-enquiry-api
- baseURL: https://api.payments.ca
  baseurl_source: contract
  description: Update Extract Resource
  name: Payments Canada Update Extract Resource API
  slug: payments-canada-update-extract-resource-api
artifact_total: 42
collections:
- collection_type: open
  name: CCIN Output API
  slug: open-ccin-extracts-api
- collection_type: open
  name: CCIN Output API
  slug: open-ccin-lookup-api
- collection_type: open
  name: FIF Output API
  slug: open-fif-branch-api
- collection_type: open
  name: FIF Output API
  slug: open-fif-extracts-api
- collection_type: open
  name: Payment Capacity Balance Report
  slug: open-rtr-balance-report-api
- collection_type: open
  name: Inbound Exchange Heartbeat API
  slug: open-rtr-inbound-csp-heartbeat-api
- collection_type: open
  name: Inbound Participant Payment API
  slug: open-rtr-inbound-participant-payment-api
- collection_type: open
  name: Interest Report
  slug: open-rtr-interest-report-api
common:
- group: design
  href: https://artifacts.apis.io/payments-canada/rules/payments-canada-rules.yml
  title: ''
  type: Spectral
  url: rules/payments-canada-rules.yml
- group: design
  href: https://artifacts.apis.io/payments-canada/json-ld/payments-canada-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payments-canada-context.jsonld
- group: design
  href: https://artifacts.apis.io/payments-canada/vocabulary/payments-canada-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payments-canada-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/payments-canada/hosts/payments-canada-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/payments-canada-hosts.yml
- group: build
  href: https://artifacts.apis.io/payments-canada/integrations/payments-canada-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/payments-canada-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/payments-canada/vendors/payments-canada-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/payments-canada-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.payments.ca/about/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.payments.ca/rss.xml
- group: other
  href: https://artifacts.apis.io/payments-canada/capabilities/payments-canada-capability-edges.yml
  title: Payments Canada Business Capability Map
  type: X-CapabilityMap
  url: capabilities/payments-canada-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/rtr-inbound-participant-payment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rtr-inbound-participant-payment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/rtr-inbound-csp-heartbeat-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rtr-inbound-csp-heartbeat-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/rtr-interest-report-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rtr-interest-report-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/rtr-balance-report-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rtr-balance-report-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/fif-extracts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fif-extracts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/fif-branch-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fif-branch-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/ccin-extracts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ccin-extracts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payments-canada/overlays/ccin-lookup-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ccin-lookup-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/payments-canada/security/payments-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payments-canada-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/payments-canada/agentic-access/payments-canada-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payments-canada-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payments-canada/scopes/payments-canada-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/payments-canada-scopes.yml
- group: auth
  href: https://artifacts.apis.io/payments-canada/authentication/payments-canada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payments-canada-authentication.yml
- group: design
  href: https://artifacts.apis.io/payments-canada/conventions/payments-canada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payments-canada-conventions.yml
- group: design
  href: https://artifacts.apis.io/payments-canada/errors/payments-canada-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payments-canada-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payments-canada/conformance/payments-canada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payments-canada-conformance.yml
- group: design
  href: https://artifacts.apis.io/payments-canada/lifecycle/payments-canada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payments-canada-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payments-canada/data-model/payments-canada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payments-canada-data-model.yml
- group: agent
  href: https://artifacts.apis.io/payments-canada/well-known/payments-canada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payments-canada-well-known.yml
- group: start
  href: https://artifacts.apis.io/payments-canada/sandbox/payments-canada-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payments-canada-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/payments-canada/mcp/payments-canada-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/payments-canada-mcp.yml
- group: agent
  href: https://artifacts.apis.io/payments-canada/llms/payments-canada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payments-canada-llms.txt
- group: agent
  href: https://artifacts.apis.io/payments-canada/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.payments.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.payments.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.payments.ca/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.payments.ca/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paymentscanada
- group: other
  title: ''
  type: APIStandards
  url: https://developer.payments.ca/payments-canada-api-standards
- group: build
  title: ''
  type: Postman
  url: https://github.com/paymentscanada/api-toolkit/tree/develop/postman-collection
- group: operate
  title: ''
  type: Support
  url: https://developer.payments.ca/content/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.payments.ca/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.payments.ca/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payments-canada
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/paymentscanada
- group: commercial
  href: https://artifacts.apis.io/payments-canada/terms/payments-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payments-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payments-canada/privacy/payments-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payments-canada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payments-canada/eligibility/payments-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payments-canada-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/payments-canada/ai-preferences/payments-canada-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/payments-canada-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/payments-canada/data-license/payments-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payments-canada-data-license.yml
created: '2026-07-23'
description: Payments Canada (formerly the Canadian Payments Association) is the public-purpose organization created by federal statute (the Canadian Payments Act) that owns and operates Canada's core national payment clearing and settlement infrastructure, under the oversight of the Bank of Canada and the Minister of Finance. Its members are Canada's financial institutions. It operates Lynx (the high-value, ISO 20022 real-time gross settlement system that replaced LVTS), the Automated Clearing Settlement System (ACSS, Canada's retail batch/ACH rail), and is building the Real-Time Rail (RTR) — a 24/7/365 irrevocable faster-payments system fully based on the ISO 20022 messaging standard. Payments Canada is payments infrastructure, distinct from Canada's Consumer-Driven Banking (open banking) framework, which is legislated but not yet operational and overseen by the FCAC. It runs a real, publicly registerable API developer portal (developer.payments.ca, launched February 19, 2020) exposing
  member/registered-user sandbox and data-extract APIs — including downloadable RTR sandbox OpenAPI specifications — secured with OAuth2 client-credentials (Consumer Key/Secret via Apigee); production access is license/agreement gated.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AdmiResponse
  property_count: 1
  slug: payments-canada-admi-response
- name: BalanceRequest
  property_count: 2
  slug: payments-canada-balance-request
- name: BalanceResponse
  property_count: 1
  slug: payments-canada-balance-response
- name: InterestRequest
  property_count: 2
  slug: payments-canada-interest-request
- name: InterestResponse
  property_count: 1
  slug: payments-canada-interest-response
- name: Master Extract Record
  property_count: 20
  slug: payments-canada-master-extract-record
- name: MasterRecord
  property_count: 20
  slug: payments-canada-master-record
- name: PacsResponse
  property_count: 1
  slug: payments-canada-pacs-response
- name: ReceiveHeartbeat
  property_count: 2
  slug: payments-canada-receive-heartbeat
- name: SendPayment
  property_count: 2
  slug: payments-canada-send-payment
- name: SendStatusEnquiry
  property_count: 2
  slug: payments-canada-send-status-enquiry
- name: Update Extract Record
  property_count: 18
  slug: payments-canada-update-extract-record
- name: UpdatesRecord
  property_count: 21
  slug: payments-canada-updates-record
jsonld:
- class_count: 14
  name: Payments Canada Context
  property_count: 49
  slug: payments-canada-context
layout: provider
modified: '2026-10-06'
name: Payments Canada
nav: Providers
network: true
overview: 'Payments Canada publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including application level heartbeat API, Ccin Extract Resource API, Fif Branches Resource API, and 9 more. Tagged areas include Financial Services, Payments, Canada, Payment Infrastructure, and Clearing and Settlement.


  The Payments Canada catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Payments Canada''s developer surface includes authentication, sandbox, documentation, getting-started guide, support, and 43 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Payments Canada API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: payments-canada-rules
scopes:
- name: Payments Canada Scopes
  scope_count: 1
  slug: payments-canada-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 19.5
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.1
  coverage:
    artifact_dirs: 40
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.2
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 64.1
    developer_ergonomics: 71.4
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payments-canada/payments-canada-2026-08-07T191642.png
security:
- kind: authentication
  name: Payments Canada Authentication
  slug: payments-canada-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Payments Canada Domain Security
  slug: payments-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Look up Canadian financial-institution and creditor reference data
  slug: payments-canada-lookup-reference-data
  url: https://artifacts.apis.io/payments-canada/skills/payments-canada-lookup-reference-data.md
- name: retrieve-rtr-interest-and-balance-reports
  slug: payments-canada-rtr-account-reports
  url: https://artifacts.apis.io/payments-canada/skills/payments-canada-rtr-account-reports.md
- name: send-an-rtr-credit-transfer-and-check-its-status
  slug: payments-canada-send-rtr-payment
  url: https://artifacts.apis.io/payments-canada/skills/payments-canada-send-rtr-payment.md
slug: payments-canada
tags:
- Financial Services
- Payments
- Canada
- Payment Infrastructure
- Clearing and Settlement
- Real-Time Rail
- ISO 20022
- Lynx
- Crown Corporation
- Faster Payments
website: https://www.payments.ca/
---
