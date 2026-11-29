---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Weel Agentic Access
  operation_count: 51
  slug: weel-agentic-access
  summary_line: 51 operations · 27 acting
api_count: 1
apis:
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to manage GL codes (accounting codes) for your business. GL codes are used to classify expenses for bookkeeping export. Businesses with a connected accounting integr
  name: Weel Accounting Codes API
  slug: weel-accounting-codes-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve and manage budget member data, including listing budget members and fetching individual budget member details.
  name: Weel Budget Members API
  slug: weel-budget-members-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve and manage budget owners. A budget owner is a user (or pending invite) who can approve spend, top up, and otherwise manage the budget. A budget must alwa
  name: Weel Budget Owners API
  slug: weel-budget-owners-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve and create budget topups. Topups are used to increase or decrease the available amount of a budget or budget member. Topups will be automatically approve
  name: Weel Budget Topups API
  slug: weel-budget-topups-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve and manage budget data, including listing budgets and fetching individual budget details. Budgets are organised in a hierarchy where a budget can have mu
  name: Weel Budgets API
  slug: weel-budgets-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: 'This group of endpoints allow you to manage expense categories for your business. Categories classify transactions. System-defined categories (`custom: false`) can only have their `enabled` state togg'
  name: Weel Categories API
  slug: weel-categories-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to link custom fields to budgets, controlling which budgets have a custom field assigned.
  name: Weel Custom Field Budgets API
  slug: weel-custom-field-budgets-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to manage the list options for a `LIST` type custom field. Options created via the Public API can be disabled or deleted.
  name: Weel Custom Field Options API
  slug: weel-custom-field-options-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: 'This group of endpoints allows you to create and manage custom fields (dimensions/cost centres) for your business. Custom fields can be of type `LIST` (with predefined options) or `FREE_TEXT`. Custom '
  name: Weel Custom Fields API
  slug: weel-custom-fields-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to create, list, and cancel pending user invitations. An invite exists until the recipient accepts it, at which point they appear as a user in the Users endpoints.
  name: Weel Invites API
  slug: weel-invites-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve the roles available within a business and the permissions assigned to each role.
  name: Weel Roles API
  slug: weel-roles-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve a list of balances for the required period for a given business.
  name: Weel Statements API
  slug: weel-statements-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve the tax rates configured for your business. Tax rates are read-only via the Public API. For businesses with a connected accounting integration (Xero, MYO
  name: Weel Tax Rates API
  slug: weel-tax-rates-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve and manage transaction data, including listing transactions with various filters and fetching individual transaction details.
  name: Weel Transactions API
  slug: weel-transactions-api
- baseURL: https://public.letsweel.com
  baseurl_source: declared
  description: This group of endpoints allows you to retrieve and manage user data, including listing users and fetching individual user details.
  name: Weel Users API
  slug: weel-users-api
artifact_total: 28
collections:
- collection_type: open
  name: Weel OpenAPI
  slug: open-weel
common:
- group: commercial
  href: https://artifacts.apis.io/weel/plans/weel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/weel/capabilities/weel-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/weel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weel/mcp/weel-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/weel-mcp.yml
- group: other
  href: https://artifacts.apis.io/weel/overlays/weel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/weel-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/weel/agentic-access/weel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weel/security/weel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weel/security/weel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weel/authentication/weel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weel-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://letsweel.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.letsweel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.letsweel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.letsweel.com/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.letsweel.com/getting-started/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://letsweel.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://letsweel.com/product-updates
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.letsweel.com/
- group: auth
  href: https://artifacts.apis.io/weel/security/weel-trust-center.yml
  title: ''
  type: Compliance
  url: security/weel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/weel/security/weel-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/weel-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/weel/well-known/weel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/weel/well-known/weel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weel-security.txt
- group: agent
  href: https://artifacts.apis.io/weel/llms/weel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weel-llms.txt
- group: agent
  href: https://artifacts.apis.io/weel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/weel/changelog/weel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/weel-changelog.yml
- group: operate
  title: ''
  type: Support
  url: https://help.letsweel.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://letsweel.com/resources/the-weelhouse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://letsweel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://letsweel.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.letsweel.com/app/business-signup
- group: other
  href: https://artifacts.apis.io/weel/compliance/weel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/weel-compliance.yml
- group: other
  href: https://artifacts.apis.io/weel/eligibility/weel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weel-eligibility.yml
created: '2026-07-24'
description: Weel (formerly DiviPay, operated by Weel Pty Ltd) is a Melbourne-based all-in-one spend management platform for finance teams in Australia and New Zealand, serving over 4,000 finance teams and 60,000+ card holders. Weel issues virtual and physical Visa debit cards with real-time limits and controls, and layers accounts payable automation, expense management, reimbursements, subscription management, budgets, and approval policies on top. Rather than operating payment rails directly, Weel sits on the spend and AP/AR seam, syncing approved spend into Xero, QuickBooks, MYOB, and NetSuite. On the API posture, Weel ships a genuine public developer portal at developer.letsweel.com (Redocly-based) documenting a single RESTful "Weel Open API" that both reads and writes budgets, users, transactions, custom fields, accounting codes, categories, invites, and top-ups, authenticated with a bearer API key generated in-app. API access is an Enterprise-tier capability. No public webhooks, Postman
  collection, or OAuth flow are documented as of this review.
finops:
- has_sources: true
  method: derived
  name: Weel Finops
  primary_unit: platform fee
  service_category: ''
  slug: weel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Weel
nav: Providers
network: true
overview: 'Weel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounting Codes API, Budget Members API, Budget Owners API, and 12 more. Tagged areas include Payments, Australia, Spend Management, Expense Management, and Corporate Cards.


  The Weel catalog on APIs.io includes 1 Spectral governance ruleset.


  Weel''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, changelog, support, and 23 more developer resources.'
plans:
- name: Weel Plans Pricing
  plan_count: 3
  slug: weel-plans-pricing
- name: Weel Price Estimates
  plan_count: 0
  slug: weel-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Weel API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 9
  slug: weel-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 19.5
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.86
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 67.6
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/weel/weel-2026-08-17T082857.png
security:
- kind: authentication
  name: Weel Authentication
  slug: weel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weel Domain Security
  slug: weel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Weel Vulnerability Disclosure
  slug: weel-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Weel Trust Center
  slug: weel-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, ISO 27001:2022
skill_count: 3
skills:
- name: Create and fund Weel budgets
  slug: weel-manage-budgets
- name: Provision and manage Weel users
  slug: weel-provision-users
- name: Reconcile Weel transactions to the chart of accounts
  slug: weel-reconcile-transactions
slug: weel
tags:
- Payments
- Australia
- Spend Management
- Expense Management
- Corporate Cards
- Accounts Payable
- Card Issuing
- Reimbursement
- Budgets
- Fintech
website: https://letsweel.com/
---
