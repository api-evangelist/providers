---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Chime Agentic Access
  operation_count: 7
  slug: chime-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.chimebank.com/chime/v1
  baseurl_source: declared
  description: Legacy partner authentication
  name: Chime Authentication API
  slug: chime-authentication-api
- baseURL: https://api.chimebank.com/chime/v1
  baseurl_source: declared
  description: Access account statements
  name: Chime Statements API
  slug: chime-statements-api
- baseURL: https://api.chimebank.com/chime/v1
  baseurl_source: declared
  description: Access transaction history
  name: Chime Transactions API
  slug: chime-transactions-api
- baseURL: https://api.chimebank.com/chime/v1
  baseurl_source: declared
  description: Access user account information
  name: Chime Users API
  slug: chime-users-api
- baseURL: https://api.chimebank.com/chime/v1
  baseurl_source: declared
  description: OAuth 2.0 authorization and token management
  name: Chime O Auth API
  slug: chime-oauth-api
artifact_total: 34
collections:
- collection_type: open
  name: Chime Partner Authentication API
  slug: open-chime-authentication-api
- collection_type: open
  name: Chime Partner Authentication OAuth API
  slug: open-chime-oauth-api
- collection_type: open
  name: Chime Partner Authentication Statements API
  slug: open-chime-statements-api
- collection_type: open
  name: Chime Partner Authentication Transactions API
  slug: open-chime-transactions-api
- collection_type: open
  name: Chime Partner Authentication Users API
  slug: open-chime-users-api
common:
- group: design
  href: https://artifacts.apis.io/chime/rules/chime-rules.yml
  title: ''
  type: Spectral
  url: rules/chime-rules.yml
- group: design
  href: https://artifacts.apis.io/chime/rules/chime-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chime-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chime/json-ld/chime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chime-context.jsonld
- group: design
  href: https://artifacts.apis.io/chime/vocabulary/chime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chime/data-model/chime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chime-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/chime
- group: design
  href: https://artifacts.apis.io/chime/errors/chime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chime-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chime/conformance/chime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chime-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chime/llms/chime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chime-llms.txt
- group: other
  href: https://artifacts.apis.io/chime/hosts/chime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chime-hosts.yml
- group: other
  href: https://artifacts.apis.io/chime/vendors/chime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chime-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.chime.com/docs/introduction-1
- group: other
  href: https://artifacts.apis.io/chime/capabilities/chime-capability-edges.yml
  title: Chime Business Capability Map
  type: CapabilityMap
  url: capabilities/chime-capability-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.chime.com/changelog
- group: agent
  href: https://artifacts.apis.io/chime/agentic-access/chime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chime-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chime/security/chime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chime/security/chime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chime-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chime/authentication/chime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chime-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.chime.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.chime.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/chimehq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chime-card
- group: commercial
  title: ''
  type: Pricing
  url: https://chime.me/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chime.com/
- group: other
  title: ''
  type: X
  url: https://x.com/chime
- group: commercial
  href: https://artifacts.apis.io/chime/plans/chime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chime/rate-limits/chime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chime/finops/chime-finops.yml
  title: ''
  type: FinOps
  url: finops/chime-finops.yml
created: '2026-06-13'
description: Chime is a neobank and fintech platform offering fee-free checking and savings accounts, early paycheck access, credit building, and peer-to-peer payment features for consumer banking. The Chime Partner API enables developers to access user account information, transaction details, account balances, statements, and payment initiation through OAuth 2.0 authentication.
examples:
- key_count: 4
  name: Get Transactions Response
  slug: get-transactions-response
- key_count: 3
  name: Get User Response
  slug: get-user-response
- key_count: 6
  name: Oauth Token Request
  slug: oauth-token-request
- key_count: 5
  name: Oauth Token Response
  slug: oauth-token-response
finops:
- has_sources: false
  method: generated
  name: Chime Finops
  primary_unit: ''
  service_category: ''
  slug: chime-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chime.png
json_schemas:
- name: ChimeAccount
  property_count: 7
  slug: chime-account
- name: AuthorizationCodeRequest
  property_count: 6
  slug: chime-authorization-code-request
- name: LegacyAuthResponse
  property_count: 2
  slug: chime-legacy-auth-response
- name: LegacySignInRequest
  property_count: 4
  slug: chime-legacy-sign-in-request
- name: RefreshTokenRequest
  property_count: 4
  slug: chime-refresh-token-request
- name: Statement
  property_count: 7
  slug: chime-statement
- name: TokenResponse
  property_count: 5
  slug: chime-token-response
- name: TransactionList
  property_count: 4
  slug: chime-transaction-list
- name: ChimeTransaction
  property_count: 9
  slug: chime-transaction
- name: User
  property_count: 3
  slug: chime-user
jsonld:
- class_count: 25
  name: Chime Context
  property_count: 7
  slug: chime-context
layout: provider
modified: '2026-06-13'
name: Chime
nav: Providers
network: true
overview: 'Chime publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Statements API, Transactions API, and 2 more. Tagged areas include Fintech, Neobank, Banking, Checking Accounts, and Savings Accounts.


  The Chime catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Chime''s developer surface includes getting-started guide, changelog, authentication, documentation, pricing, and 23 more developer resources.'
plans:
- name: Chime Plans Pricing
  plan_count: 4
  slug: chime-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: Chime Rate Limits
  slug: chime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Chime — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: chime-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Chime API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 3
  slug: chime-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.9
  coverage:
    artifact_dirs: 30
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 68.6
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chime/chime-2026-06-20T174317.png
security:
- kind: authentication
  name: Chime Authentication
  slug: chime-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Chime Domain Security
  slug: chime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chime Vulnerability Disclosure
  slug: chime-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: chime
tags:
- Fintech
- Neobank
- Banking
- Checking Accounts
- Savings Accounts
- Early Paycheck Access
- Credit Building
- Peer-to-Peer Payments
- Consumer Banking
- Consumer Finance
website: https://www.chime.com/
---
