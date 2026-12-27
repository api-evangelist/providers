---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 3
  name: Sivo Agentic Access
  operation_count: 95
  slug: sivo-agentic-access
  summary_line: 95 operations · 41 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The Accounts API from Sivo, for accounts.
  name: Sivo Accounts API
  slug: sivo-accounts-api
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The API authentication API from Sivo, for api authentication.
  name: Sivo API authentication API
  slug: sivo-api-authentication-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Balances API from Sivo, for balances.
  name: Sivo Balances API
  slug: sivo-balances-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Beneficiaries API from Sivo, for beneficiaries.
  name: Sivo Beneficiaries API
  slug: sivo-beneficiaries-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Borrowers API from Sivo, for borrowers.
  name: Sivo Borrowers API
  slug: sivo-borrowers-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Capital API from Sivo, for capital.
  name: Sivo Capital API
  slug: sivo-capital-api
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The Core resources API from Sivo, for core resources.
  name: Sivo Core resources API
  slug: sivo-core-resources-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Debt Line Management API from Sivo, for debt line management.
  name: Sivo Debt Line Management API
  slug: sivo-debt-line-management-api
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The Debt Lines API from Sivo, for debt lines.
  name: Sivo Debt Lines API
  slug: sivo-debt-lines-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Loans and Cards API from Sivo, for loans and cards.
  name: Sivo Loans and Cards API
  slug: sivo-loans-and-cards-api
- baseURL: https://auth.sivo.com
  baseurl_source: declared
  description: The Oauth2 API from Sivo, for oauth2.
  name: Sivo Oauth2 API
  slug: sivo-oauth2-api
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The Payment API from Sivo, for payment.
  name: Sivo Payment API
  slug: sivo-payment-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Payments and Disbursements API from Sivo, for payments and disbursements.
  name: Sivo Payments and Disbursements API
  slug: sivo-payments-and-disbursements-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Payments API from Sivo, for payments.
  name: Sivo Payments API
  slug: sivo-payments-api
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The Receivables API from Sivo, for receivables.
  name: Sivo Receivables API
  slug: sivo-receivables-api
- baseURL: https://core.sivo.com
  baseurl_source: declared
  description: The snbx API from Sivo, for snbx.
  name: Sivo Snbx API
  slug: sivo-snbx-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Transactions API from Sivo, for transactions.
  name: Sivo Transactions API
  slug: sivo-transactions-api
- baseURL: https://dev.sivo.com/v1
  baseurl_source: declared
  description: The Yield Management API from Sivo, for yield management.
  name: Sivo Yield Management API
  slug: sivo-yield-management-api
artifact_total: 45
common:
- group: agent
  href: https://artifacts.apis.io/sivo/agentic-access/sivo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sivo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sivo/rate-limits/sivo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sivo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sivo/rules/sivo-rules.yml
  title: ''
  type: Spectral
  url: rules/sivo-rules.yml
- group: design
  href: https://artifacts.apis.io/sivo/json-ld/sivo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sivo-context.jsonld
- group: design
  href: https://artifacts.apis.io/sivo/vocabulary/sivo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sivo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sivo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sivo/data-model/sivo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sivo-data-model.yml
- group: design
  href: https://artifacts.apis.io/sivo/conventions/sivo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sivo-conventions.yml
- group: design
  href: https://artifacts.apis.io/sivo/conventions/sivo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sivo-conventions.yml
- group: start
  href: https://artifacts.apis.io/sivo/sandbox/sivo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sivo-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sivo/authentication/sivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sivo-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sivo/lifecycle/sivo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sivo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sivo/lifecycle/sivo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sivo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sivo/errors/sivo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sivo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sivo/conformance/sivo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sivo-conformance.yml
- group: other
  href: https://artifacts.apis.io/sivo/overlays/sivo-advance-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sivo-advance-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sivo/llms/sivo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sivo-llms.txt
- group: other
  href: https://artifacts.apis.io/sivo/a2a/sivo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sivo-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sivo/well-known/sivo-viasocket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sivo-viasocket-security.txt
- group: auth
  href: https://artifacts.apis.io/sivo/well-known/sivo-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sivo-community-security.txt
- group: agent
  href: https://artifacts.apis.io/sivo/well-known/sivo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sivo-well-known.yml
- group: other
  href: https://artifacts.apis.io/sivo/hosts/sivo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sivo-hosts.yml
- group: other
  href: https://artifacts.apis.io/sivo/vendors/sivo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sivo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sivo/security/sivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sivo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sivo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sivo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sivo.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sivo.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sivo.com/reference
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sivo.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.sivo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@socialmedia_20276
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sivo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sivo.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/headlessfinance/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/headlessfinance
created: '2026-12-21'
description: Sivo is a debt-as-a-service platform that gives platforms and fintechs instant payouts, programmable debt capital and embedded finance infrastructure through APIs. Its products include Advance (turning future platform payouts into cash today), Embed (embedded capital for platforms' users), DaaS (programmatic interest-only capital for lending programs), DeFi (yield from tokenized real-world receivables) and an Exchange for trading tokenized receivables, with REST APIs and AI-enabled MCP integrations for developers.
image: https://cdn.prod.website-files.com/6931ddba36aae21eccdea0b4/6931ddba36aae21eccdea24f_Webclip.png
json_schemas:
- name: AuthorizationCodeRequest
  property_count: 8
  slug: sivo-authorization-code-request
- name: beneficiaryCreate
  property_count: 32
  slug: sivo-beneficiary-create
- name: beneficiary
  property_count: 33
  slug: sivo-beneficiary
- name: businessBorrower
  property_count: 11
  slug: sivo-business-borrower
- name: Nfe
  property_count: 0
  slug: sivo-nfe
- name: Nif
  property_count: 0
  slug: sivo-nif
- name: Nit
  property_count: 0
  slug: sivo-nit
- name: RefreshTokenRequest
  property_count: 4
  slug: sivo-refresh-token-request
- name: Ruc
  property_count: 0
  slug: sivo-ruc
- name: savedDebtLine
  property_count: 0
  slug: sivo-saved-debt-line
- name: savedReceivable
  property_count: 0
  slug: sivo-saved-receivable
- name: savedReport
  property_count: 10
  slug: sivo-saved-report
jsonld:
- class_count: 120
  name: Sivo Context
  property_count: 250
  slug: sivo-context
layout: provider
modified: '2026-12-24'
name: Sivo
nav: Providers
network: true
overview: 'Sivo publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, API authentication API, Balances API, and 15 more. Tagged areas include Company, Fintech, Embedded Finance, Lending, and Debt Capital.


  The Sivo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sivo''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, and 30 more developer resources.'
plans:
- name: Sivo Plans Pricing
  plan_count: 0
  slug: sivo-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Sivo Rate Limits
  slug: sivo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Sivo API Rules
  rule_count: 51
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 13
  slug: sivo-rules
scopes:
- name: Sivo Scopes
  scope_count: 0
  slug: sivo-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.39
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 74.2
    developer_ergonomics: 64.5
    discoverability: 89.3
    operational_transparency: 59.5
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
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Sivo Authentication
  slug: sivo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sivo Domain Security
  slug: sivo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: sivo-beneficiary-management
  slug: sivo-beneficiary-management
  url: https://artifacts.apis.io/sivo/skills/sivo-beneficiary-management.md
- name: sivo-draw-debt-line
  slug: sivo-draw-debt-line
  url: https://artifacts.apis.io/sivo/skills/sivo-draw-debt-line.md
- name: sivo-manage-debt-line
  slug: sivo-manage-debt-line
  url: https://artifacts.apis.io/sivo/skills/sivo-manage-debt-line.md
- name: sivo-pay-beneficiary
  slug: sivo-pay-beneficiary
  url: https://artifacts.apis.io/sivo/skills/sivo-pay-beneficiary.md
- name: sivo-refresh-and-revoke
  slug: sivo-refresh-and-revoke
  url: https://artifacts.apis.io/sivo/skills/sivo-refresh-and-revoke.md
- name: sivo-yield-account-withdraw
  slug: sivo-yield-account-withdraw
  url: https://artifacts.apis.io/sivo/skills/sivo-yield-account-withdraw.md
- name: sivo-yield-management-create-and-withdraw
  slug: sivo-yield-management-create-and-withdraw
  url: https://artifacts.apis.io/sivo/skills/sivo-yield-management-create-and-withdraw.md
slug: sivo
tags:
- Company
- Fintech
- Embedded Finance
- Lending
- Debt Capital
- Payouts
- Debt as a Service
- Receivables
website: https://www.sivo.com/
---
