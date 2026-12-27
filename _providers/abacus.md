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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Abacus Agentic Access
  operation_count: 8
  slug: abacus-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 3
apis:
- baseURL: https://api.abacus.com
  baseurl_source: declared
  description: OAuth 2.0 authentication operations
  name: Abacus Authentication API
  slug: abacus-authentication-api
- baseURL: https://api.abacus.com
  baseurl_source: declared
  description: Expense report management and operations
  name: Abacus Expenses API
  slug: abacus-expenses-api
- baseURL: https://api.abacus.com
  baseurl_source: declared
  description: Member management operations for inviting and managing expense users
  name: Abacus Members API
  slug: abacus-members-api
artifact_total: 56
collections:
- collection_type: open
  name: Abacus Authentication API
  slug: open-abacus-authentication-api
- collection_type: open
  name: Abacus Authentication Expenses API
  slug: open-abacus-expenses-api
- collection_type: open
  name: Abacus Authentication Members API
  slug: open-abacus-members-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/abacus/overview
- group: commercial
  href: https://artifacts.apis.io/abacus/plans/abacus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abacus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abacus/rate-limits/abacus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abacus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abacus/finops/abacus-finops.yml
  title: ''
  type: FinOps
  url: finops/abacus-finops.yml
- group: agent
  href: https://artifacts.apis.io/abacus/agentic-access/abacus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abacus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/abacus/security/abacus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abacus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abacus/security/abacus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abacus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/abacus/authentication/abacus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abacus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/abacus/scopes/abacus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/abacus-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.abacus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.abacus.com/hc/en-us/articles/12493681200269-Abacus-API
- group: operate
  title: ''
  type: Support
  url: https://support.abacus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.emburse.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.emburse.com/
- group: design
  title: Abacus Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/abacus/refs/heads/main/rules/abacus-spectral-rules.yml
- group: design
  title: Abacus Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/abacus/refs/heads/main/vocabulary/abacus-vocabulary.yaml
- group: design
  title: Abacus API JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/abacus/refs/heads/main/json-ld/abacus-api-context.jsonld
created: '2024-01-15'
description: Abacus (now part of Emburse Spend) is an expense management platform that allows businesses to streamline expense reporting, receipts, and reimbursements. The Abacus API is available to partners and enterprise customers, providing programmatic access to member management and expense operations using OAuth 2.0 authentication.
examples:
- key_count: 11
  name: Abacus Expense Example
  slug: abacus-expense-example
- key_count: 4
  name: Abacus Expense List Response Example
  slug: abacus-expense-list-response-example
- key_count: 5
  name: Abacus Invite Member Request Example
  slug: abacus-invite-member-request-example
- key_count: 8
  name: Abacus Member Example
  slug: abacus-member-example
- key_count: 4
  name: Abacus Member List Response Example
  slug: abacus-member-list-response-example
- key_count: 3
  name: Abacus Oauth Token Request Example
  slug: abacus-oauth-token-request-example
- key_count: 3
  name: Abacus Oauth Token Response Example
  slug: abacus-oauth-token-response-example
- key_count: 3
  name: Abacus Update Member Request Example
  slug: abacus-update-member-request-example
features:
- description: Invite, update, and suspend organization members programmatically
  name: Member Management
- description: Retrieve and filter expense reports by status, member, and date range
  name: Expense Tracking
- description: Secure API access using client credentials grant flow
  name: OAuth 2.0 Authentication
- description: Link receipts to expense reports via URL references
  name: Receipt Management
- description: Categorize expenses across meals, travel, lodging, office supplies, and software
  name: Multi-category Expenses
- description: Paginated API responses with configurable page sizes
  name: Paginated Results
finops:
- has_sources: false
  method: generated
  name: Abacus Finops
  primary_unit: request
  service_category: API
  slug: abacus-finops
  template: true
image: /assets/icons/abacus.png
integrations:
- description: Sync expense data with QuickBooks for accounting reconciliation
  name: QuickBooks
- description: Integrate with Xero for automated expense accounting
  name: Xero
- description: Connect expense reports with NetSuite ERP
  name: NetSuite
- description: Sync expenses with Sage Intacct for financial management
  name: Sage Intacct
json_schemas:
- name: ExpenseListResponse
  property_count: 4
  slug: abacus-expense-list-response
- name: Expense
  property_count: 11
  slug: abacus-expense
- name: InviteMemberRequest
  property_count: 5
  slug: abacus-invite-member-request
- name: MemberListResponse
  property_count: 4
  slug: abacus-member-list-response
- name: Member
  property_count: 8
  slug: abacus-member
- name: OAuthTokenRequest
  property_count: 3
  slug: abacus-oauth-token-request
- name: OAuthTokenResponse
  property_count: 3
  slug: abacus-oauth-token-response
- name: UpdateMemberRequest
  property_count: 3
  slug: abacus-update-member-request
json_structures:
- name: Abacus Expense List Response Structure
  property_count: 4
  slug: abacus-expense-list-response-structure
- name: Abacus Expense Structure
  property_count: 11
  slug: abacus-expense-structure
- name: Abacus Invite Member Request Structure
  property_count: 5
  slug: abacus-invite-member-request-structure
- name: Abacus Member List Response Structure
  property_count: 4
  slug: abacus-member-list-response-structure
- name: Abacus Member Structure
  property_count: 8
  slug: abacus-member-structure
- name: Abacus Oauth Token Request Structure
  property_count: 3
  slug: abacus-oauth-token-request-structure
- name: Abacus Oauth Token Response Structure
  property_count: 3
  slug: abacus-oauth-token-response-structure
- name: Abacus Update Member Request Structure
  property_count: 3
  slug: abacus-update-member-request-structure
jsonld:
- class_count: 8
  name: Abacus Api Context
  property_count: 27
  slug: abacus-api-context
layout: provider
modified: '2026-05-19'
name: Abacus
nav: Providers
network: true
overview: 'Abacus is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Authentication API, Expenses API, and Members API. Tagged areas include Accounting, Expense Management, Finance, and Reimbursement.


  The Abacus catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Abacus'' developer surface includes authentication, documentation, support, and 14 more developer resources.'
plans:
- name: Abacus Plans Pricing
  plan_count: 3
  slug: abacus-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Abacus Rate Limits
  slug: abacus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Abacus — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: abacus-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Abacus API Rules
  rule_count: 46
  severity_counts:
    error: 13
    hint: 0
    info: 7
    warn: 26
  slug: abacus-spectral-rules
scopes:
- name: Abacus Scopes
  scope_count: 3
  slug: abacus-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 31.9
    developer_ergonomics: 12.8
    discoverability: 62.5
    operational_transparency: 16.7
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abacus/abacus-2026-06-20T163056.png
security:
- kind: authentication
  name: Abacus Authentication
  slug: abacus-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Abacus Domain Security
  slug: abacus-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Abacus Vulnerability Disclosure
  slug: abacus-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: abacus
tags:
- Accounting
- Expense Management
- Finance
- Reimbursement
use_cases:
- description: Automatically invite new employees to the expense platform via API
  name: Employee Onboarding
- description: Programmatically suspend departed employees from expense access
  name: Employee Offboarding
- description: Retrieve and reconcile expense reports for accounting integration
  name: Expense Reconciliation
- description: Pull expense data by category, member, or date range for reporting
  name: Spend Analytics
- description: Connect Abacus expense data with ERP and accounting systems
  name: Third-party Integration
website: https://www.abacus.com/
---
