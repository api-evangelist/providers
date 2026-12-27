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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.lendkey.com/esign
  baseurl_source: declared
  description: Endpoints for creating and managing loan application contracts
  name: LendKey Application Contracts API
  slug: lendkey-application-contracts-api
- baseURL: https://proxy.kong.lkeyprod.com/integration/
  baseurl_source: declared
  description: The applications API from LendKey — 1 operation(s) for applications.
  name: LendKey Applications API
  slug: lendkey-applications-api
- baseURL: https://proxy.kong.lkeyprod.com/integration/
  baseurl_source: declared
  description: The auth API from LendKey — 1 operation(s) for auth.
  name: LendKey Auth API
  slug: lendkey-auth-api
- baseURL: https://api.lendkey.com/esign
  baseurl_source: declared
  description: OAuth2 authentication endpoints
  name: LendKey Authentication API
  slug: lendkey-authentication-api
- baseURL: https://proxy.kong.lkeyprod.com/integration/
  baseurl_source: declared
  description: The Credit Risk API from LendKey — 4 operation(s) for credit risk.
  name: LendKey Credit Risk API
  slug: lendkey-credit-risk-api
- baseURL: https://api.lendkey.com/TreasuryMgmt
  baseurl_source: declared
  description: Disbursement processing and cancellation
  name: LendKey Disbursements API
  slug: lendkey-disbursements-api
- baseURL: https://proxy.kong.lkeyprod.com/integration/
  baseurl_source: declared
  description: The email API from LendKey — 2 operation(s) for email.
  name: LendKey Email API
  slug: lendkey-email-api
- baseURL: https://api.lendkey.com/lo_partnerintegrationinternalapi
  baseurl_source: declared
  description: Internal API operations for request logging
  name: LendKey Internal API
  slug: lendkey-internal-api
- baseURL: https://proxy.kong.lkeyprod.com/integration/
  baseurl_source: declared
  description: The leads API from LendKey — 1 operation(s) for leads.
  name: LendKey Leads API
  slug: lendkey-leads-api
- baseURL: https://api.lendkey.com/TreasuryMgmt
  baseurl_source: declared
  description: Capital ledger operations
  name: LendKey Ledger Management API
  slug: lendkey-ledger-management-api
- baseURL: https://api.lendkey.com/esign
  baseurl_source: declared
  description: Manage DocuSign template assignments for lenders
  name: LendKey Lender Templates API
  slug: lendkey-lender-templates-api
- baseURL: https://api.lendkey.com/TreasuryMgmt
  baseurl_source: declared
  description: Loan creation and management
  name: LendKey Loans API
  slug: lendkey-loans-api
- baseURL: https://proxy.kong.lkeyprod.com/integration/
  baseurl_source: declared
  description: The onboarding API from LendKey — 1 operation(s) for onboarding.
  name: LendKey Onboarding API
  slug: lendkey-onboarding-api
- baseURL: https://api.lendkey.com/TreasuryMgmt
  baseurl_source: declared
  description: Payment and remittance processing
  name: LendKey Payments API
  slug: lendkey-payments-api
- baseURL: https://api.lendkey.com/esign
  baseurl_source: declared
  description: Endpoints for receiving DocuSign webhook notifications
  name: LendKey Webhooks API
  slug: lendkey-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Lendkey Webhooks
  slug: lendkey-webhooks
collections:
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts API
  slug: open-lendkey-application-contracts-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts applications API
  slug: open-lendkey-applications-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts auth API
  slug: open-lendkey-auth-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Authentication API
  slug: open-lendkey-authentication-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Credit Risk API
  slug: open-lendkey-credit-risk-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Disbursements API
  slug: open-lendkey-disbursements-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts email API
  slug: open-lendkey-email-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts internal API
  slug: open-lendkey-internal-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts leads API
  slug: open-lendkey-leads-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Ledger Management API
  slug: open-lendkey-ledger-management-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Lender Templates API
  slug: open-lendkey-lender-templates-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Loans API
  slug: open-lendkey-loans-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts onboarding API
  slug: open-lendkey-onboarding-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Payments API
  slug: open-lendkey-payments-api
- collection_type: open
  name: LendKey E-Sign API (via Kong Gateway) Application Contracts Webhooks API
  slug: open-lendkey-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lendkey.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/lendkey/capabilities/lendkey-capability-edges.yml
  title: LendKey Business Capability Map
  type: CapabilityMap
  url: capabilities/lendkey-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lendkey/overlays/lendkey-esign-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lendkey-esign-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.lendkey.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lendkey.com/default/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lendkey.com/default/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lendkey.com/default/documentation/integration-api
- group: start
  title: ''
  type: SignUp
  url: https://developer.lendkey.com/default/register
- group: start
  title: ''
  type: Login
  url: https://developer.lendkey.com/default/login
- group: operate
  title: ''
  type: Support
  url: https://www.lendkey.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.lendkey.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lendkey
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lendkey.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lendkey.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/lendkey/authentication/lendkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lendkey-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lendkey/scopes/lendkey-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lendkey-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lendkey/security/lendkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendkey-domain-security.yml
- group: design
  href: https://artifacts.apis.io/lendkey/conventions/lendkey-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lendkey-conventions.yml
- group: design
  href: https://artifacts.apis.io/lendkey/errors/lendkey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lendkey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lendkey/lifecycle/lendkey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lendkey-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lendkey/conformance/lendkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lendkey-conformance.yml
- group: design
  href: https://artifacts.apis.io/lendkey/data-model/lendkey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lendkey-data-model.yml
- group: start
  href: https://artifacts.apis.io/lendkey/sandbox/lendkey-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lendkey-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/lendkey/mcp/lendkey-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lendkey-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lendkey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lendkey/llms/lendkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendkey-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lendkey/terms/lendkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lendkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lendkey/privacy/lendkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lendkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lendkey/eligibility/lendkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lendkey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lendkey/ai-preferences/lendkey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lendkey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lendkey/data-license/lendkey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lendkey-data-license.yml
created: '2026-07-17'
description: LendKey Technologies is a New York based digital lending platform that lets credit unions and community banks originate, fund and service consumer loans without building the technology themselves. Its network-lending model covers private student loans, student loan refinancing, home improvement lending and auto lending, and its ALIRO platform runs loan participations and post-origination liquidity between institutions. LendKey has surpassed $8 billion in loan originations. For integrators it operates a Kong Gateway fronted API estate published through a Kong Developer Portal at developer.lendkey.com, covering origination intake (leads, soft credit pull, credit attributes, scoring and application boarding), treasury management (loan inventory, disbursements, payments and capital ledger), and DocuSign backed e-signature contracts. Access is partner gated, with OAuth2 client-credentials credentials issued through the developer portal.
image: https://www.lendkey.com/wp-content/uploads/2018/08/cropped-LK512.png
layout: provider
modified: '2026-10-06'
name: LendKey
nav: Providers
network: true
overview: 'LendKey publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Application Contracts API, Applications API, Auth API, and 12 more. Tagged areas include Company, Fintech, Lending, Loans, and Student Loans.


  The LendKey catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LendKey''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, sandbox, and 24 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: LendKey API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 8
  slug: lendkey-rules
scopes:
- name: LendKey Scopes
  scope_count: 0
  slug: lendkey-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 20.4
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.72
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 18.2
    contract_quality: 56.5
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 42.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lendkey/lendkey-2026-07-25T224904.png
security:
- kind: authentication
  name: LendKey Authentication
  slug: lendkey-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: LendKey Domain Security
  slug: lendkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: LendKey E-Sign contract flow
  slug: lendkey-esign-contract-flow
  url: https://artifacts.apis.io/lendkey/skills/lendkey-esign-contract-flow.md
- name: LendKey origination intake — lead, credit, score, board
  slug: lendkey-origination-intake
  url: https://artifacts.apis.io/lendkey/skills/lendkey-origination-intake.md
- name: LendKey Treasury loan ledger operations
  slug: lendkey-treasury-loan-ledger
  url: https://artifacts.apis.io/lendkey/skills/lendkey-treasury-loan-ledger.md
slug: lendkey
tags:
- Company
- Fintech
- Lending
- Loans
- Student Loans
- Credit Union
- Banking
- Loan Origination
- Financial Services
- Payments
- E-Signature
- Treasury
website: https://www.lendkey.com/
---
