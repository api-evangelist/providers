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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Melio Agentic Access
  operation_count: 26
  slug: melio0bc5-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.melio.com/v2
  baseurl_source: declared
  description: Accounts the entity pays from (internal) and payees it pays to (external).
  name: Melio Accounts API
  slug: melio0bc5-accounts-api
- baseURL: https://api.melio.com/v2
  baseurl_source: declared
  description: Supporting documents an entity uploads once and references from a payment.
  name: Melio Attachments API
  slug: melio0bc5-attachments-api
- baseURL: https://api.melio.com/v2
  baseurl_source: declared
  description: 'A business you onboard and operate on behalf of: its profile, compliance details, and per-operation limitations.'
  name: Melio Entities API
  slug: melio0bc5-entities-api
- baseURL: https://api.melio.com/v2
  baseurl_source: declared
  description: Money moved from an internal account to an external account, and their lifecycle.
  name: Melio Payments API
  slug: melio0bc5-payments-api
- baseURL: https://api.melio.com/v2
  baseurl_source: declared
  description: Pre-flight calculators for fees, fast-payment eligibility, and delivery estimates, plus address autocomplete and NAICS industry search for onboarding forms. No resource is created.
  name: Melio Tools API
  slug: melio0bc5-tools-api
artifact_total: 12
asyncapis:
- description: ''
  name: Melio0Bc5 Webhooks
  slug: melio0bc5-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/melio0bc5/agentic-access/melio0bc5-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/melio0bc5-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/rules/melio0bc5-rules.yml
  title: ''
  type: Spectral
  url: rules/melio0bc5-rules.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/json-ld/melio0bc5-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/melio0bc5-context.jsonld
- group: design
  href: https://artifacts.apis.io/melio0bc5/vocabulary/melio0bc5-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/melio0bc5-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/asyncapi/melio0bc5-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/melio0bc5-webhooks.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/data-model/melio0bc5-data-model.yml
  title: ''
  type: DataModel
  url: data-model/melio0bc5-data-model.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/conventions/melio0bc5-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/melio0bc5-conventions.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/conventions/melio0bc5-conventions.yml
  title: ''
  type: Conventions
  url: conventions/melio0bc5-conventions.yml
- group: start
  href: https://artifacts.apis.io/melio0bc5/sandbox/melio0bc5-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/melio0bc5-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/melio0bc5/authentication/melio0bc5-authentication.yml
  title: ''
  type: Authentication
  url: authentication/melio0bc5-authentication.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/errors/melio0bc5-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/melio0bc5-problem-types.yml
- group: design
  href: https://artifacts.apis.io/melio0bc5/conformance/melio0bc5-conformance.yml
  title: ''
  type: Conformance
  url: conformance/melio0bc5-conformance.yml
- group: agent
  href: https://artifacts.apis.io/melio0bc5/llms/melio0bc5-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/melio0bc5-llms.txt
- group: agent
  href: https://artifacts.apis.io/melio0bc5/well-known/melio0bc5-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/melio0bc5-well-known.yml
- group: other
  href: https://artifacts.apis.io/melio0bc5/hosts/melio0bc5-hosts.yml
  title: ''
  type: Hosts
  url: hosts/melio0bc5-hosts.yml
- group: other
  href: https://artifacts.apis.io/melio0bc5/vendors/melio0bc5-vendors.yml
  title: ''
  type: Vendors
  url: vendors/melio0bc5-vendors.yml
- group: build
  href: https://artifacts.apis.io/melio0bc5/packages/melio0bc5-packages.yml
  title: ''
  type: SDKs
  url: packages/melio0bc5-packages.yml
- group: build
  href: https://artifacts.apis.io/melio0bc5/packages/melio0bc5-packages.yml
  title: ''
  type: Packages
  url: packages/melio0bc5-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://melio.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.melio.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://melio.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://melio.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://melio.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://accounts.melio.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://melio.com/releases/accountants2025/
- group: company
  title: ''
  type: Blog
  url: https://melio.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.melio.com/docs/api-reference/entities/list-entities
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.melio.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.melio.com/
- group: auth
  href: https://artifacts.apis.io/melio0bc5/security/melio0bc5-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/melio0bc5-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/melio0bc5/security/melio0bc5-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melio0bc5-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://melio.com
created: '2026-12-15'
description: 'Melio provides a cloud‑based business payments platform apis: - name: Melio Payouts API description: Self‑serve payouts API for partners humanURL: https://developers.melio.com/docs/api-reference baseURL: https://api.melio.com/v2 openapi: openapi/melio0bc5-openapi.json that enables small and midsize companies to pay vendors, contractors, and other bills via credit card, ACH, international transfers, and other methods. The service offers tools for expense management, invoicing, and integration with accounting software such as QuickBooks, Xero, and NetSuite. Melio’s platform also includes a developer API for automating payments and retrieving transaction data, supporting B2B payouts and embedded finance solutions.'
image: https://melio.com/wp-content/uploads/2025/12/THUMBNAIL_Homepage-scaled.png
jsonld:
- class_count: 68
  name: Melio0Bc5 Context
  property_count: 120
  slug: melio0bc5-context
layout: provider
modified: '2026-12-15'
name: Melio
nav: Providers
network: true
overview: 'Melio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Attachments API, Entities API, and 2 more. Tagged areas include Payments, Accounts Payable, Accounts Receivable, Expense Management, and B2B Payouts.


  The Melio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Melio''s developer surface includes sandbox, authentication, support, pricing, changelog, engineering blog, API reference, and 25 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Melio API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 6
  slug: melio0bc5-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 19.5
      score: 30.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.16
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 68.8
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Melio Authentication
  slug: melio0bc5-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Melio Domain Security
  slug: melio0bc5-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Melio Vulnerability Disclosure
  slug: melio0bc5-vulnerability-disclosure
  summary_line: no policy recorded
slug: melio0bc5
tags:
- Payments
- Accounts Payable
- Accounts Receivable
- Expense Management
- B2B Payouts
- Business Finance
website: https://melio.com
---
