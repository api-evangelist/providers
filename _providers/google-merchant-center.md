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
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 1
  name: Google Merchant Center Agentic Access
  operation_count: 133
  slug: google-merchant-center-agentic-access
  summary_line: 133 operations · 73 acting · 1 human-in-the-loop
api_count: 16
apis:
- baseURL: https://manufacturers.googleapis.com
  baseurl_source: declared
  description: The Accounts API from Google Merchant Center — 90 operation(s) for accounts.
  name: Google Merchant Center Accounts API
  slug: google-merchant-center-accounts-api
- baseURL: https://merchantapi.googleapis.com
  baseurl_source: declared
  description: The Issueresolution API from Google Merchant Center — 3 operation(s) for issueresolution.
  name: Google Merchant Center Issueresolution API
  phrasing_intents:
  - id: merchantapi.issueresolution.renderaccountissues
    intent: Render account issues for a merchant
    question: What issues are holding up my merchant account and what can I do about them?
  - id: merchantapi.issueresolution.renderproductissues
    intent: Render product issues for a merchant
    question: What issues are flagged on a specific product and how can I fix them?
  - id: merchantapi.issueresolution.triggeraction
    intent: Start an action on a merchant account
    question: How do I start an action on a merchant account from a third-party app?
  phrasing_ops: 3
  slug: google-merchant-center-issueresolution-api
- baseURL: https://merchantapi.googleapis.com
  baseurl_source: declared
  description: The TermsOfService API from Google Merchant Center — 3 operation(s) for termsofservice.
  name: Google Merchant Center Terms Of Service API
  phrasing_intents:
  - id: merchantapi.termsOfService.get
    intent: Get a Merchant Center terms of service version
    question: What does a specific version of the Merchant Center terms of service say?
  - id: merchantapi.termsOfService.retrieveLatest
    intent: Get the latest Merchant Center ToS for a region
    question: What is the most recent version of the Merchant Center terms of service for a region?
  - id: merchantapi.termsOfService.accept
    intent: Accept Merchant Center terms of service
    question: How do I accept the Merchant Center terms of service?
  phrasing_ops: 3
  slug: google-merchant-center-termsofservice-api
artifact_total: 27
asyncapis:
- description: ''
  name: Google Merchant Center Webhooks
  slug: google-merchant-center-webhooks
collections:
- collection_type: postman
  name: Google Merchant Center Google Merchant Accounts API
  slug: postman-google-merchant-center-accounts-api
- collection_type: postman
  name: Google Merchant Center Google Merchant Accounts Inventories API
  slug: postman-google-merchant-center-inventories-api
- collection_type: postman
  name: Google Merchant Center Google Merchant Accounts Products API
  slug: postman-google-merchant-center-products-api
- collection_type: postman
  name: Google Merchant Center Google Merchant Accounts Promotions API
  slug: postman-google-merchant-center-promotions-api
- collection_type: postman
  name: Google Merchant Center Google Merchant Accounts Reports API
  slug: postman-google-merchant-center-reports-api
- collection_type: open
  name: Google Merchant Center Google Merchant Accounts API
  slug: open-google-merchant-center-accounts-api
- collection_type: open
  name: Google Merchant Center Google Merchant Accounts Inventories API
  slug: open-google-merchant-center-inventories-api
- collection_type: open
  name: Google Merchant Center Google Merchant Accounts Products API
  slug: open-google-merchant-center-products-api
- collection_type: open
  name: Google Merchant Center Google Merchant Accounts Promotions API
  slug: open-google-merchant-center-promotions-api
- collection_type: open
  name: Google Merchant Center Google Merchant Accounts Reports API
  slug: open-google-merchant-center-reports-api
- collection_type: open
  name: Google Merchant Center Google Merchant API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-merchant-center/rules/google-merchant-center-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-merchant-center-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/rules/google-merchant-center-rules.yml
  title: ''
  type: Spectral
  url: rules/google-merchant-center-rules.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/rules/google-merchant-center-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-merchant-center-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/json-ld/google-merchant-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-merchant-center-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-merchant-center/vocabulary/google-merchant-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-merchant-center-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/asyncapi/google-merchant-center-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/google-merchant-center-webhooks.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/data-model/google-merchant-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-merchant-center-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-merchant-center/changelog/google-merchant-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-merchant-center-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/conventions/google-merchant-center-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-merchant-center-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/merchant/api/guides/compatibility/overview
- group: design
  href: https://artifacts.apis.io/google-merchant-center/lifecycle/google-merchant-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-merchant-center-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/errors/google-merchant-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-merchant-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-merchant-center/conformance/google-merchant-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-merchant-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-merchant-center/llms/google-merchant-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-merchant-center-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-merchant-center/well-known/google-merchant-center-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-merchant-center-security.txt
- group: agent
  href: https://artifacts.apis.io/google-merchant-center/well-known/google-merchant-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-merchant-center-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-merchant-center/hosts/google-merchant-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-merchant-center-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-merchant-center/integrations/google-merchant-center-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-merchant-center-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-merchant-center/packages/google-merchant-center-packages.yml
  title: ''
  type: SDKs
  url: packages/google-merchant-center-packages.yml
- group: build
  href: https://artifacts.apis.io/google-merchant-center/packages/google-merchant-center-packages.yml
  title: ''
  type: Packages
  url: packages/google-merchant-center-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S338447395:1794453669556197
- group: commercial
  href: https://artifacts.apis.io/google-merchant-center/plans/google-merchant-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-merchant-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-merchant-center/rate-limits/google-merchant-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-merchant-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-merchant-center/finops/google-merchant-center-finops.yml
  title: ''
  type: FinOps
  url: finops/google-merchant-center-finops.yml
- group: other
  href: https://artifacts.apis.io/google-merchant-center/capabilities/google-merchant-center-capability-edges.yml
  title: Google Merchant Center Business Capability Map
  type: CapabilityMap
  url: capabilities/google-merchant-center-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-merchant-center/overview
- group: agent
  href: https://artifacts.apis.io/google-merchant-center/agentic-access/google-merchant-center-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-merchant-center-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-merchant-center/security/google-merchant-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-merchant-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-merchant-center/security/google-merchant-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-merchant-center-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-merchant-center/authentication/google-merchant-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-merchant-center-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-merchant-center/scopes/google-merchant-center-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-merchant-center-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: start
  title: ''
  type: Portal
  url: https://www.google.com/retail/solutions/merchant-center/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/shopping-content/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/merchant/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.google.com/retail/solutions/merchant-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-merchant-center/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
- group: commercial
  href: https://artifacts.apis.io/google-merchant-center/terms/google-merchant-center-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-merchant-center-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-merchant-center/eligibility/google-merchant-center-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-merchant-center-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-merchant-center/data-license/google-merchant-center-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-merchant-center-data-license.yml
created: '2026-03-13'
description: The Google Merchant API enables programmatic management of Merchant Center accounts including product data, inventories, promotions, reports, conversions, and order tracking. It replaces the Content API for Shopping and provides access to manage product feeds, local and regional inventory, and shopping campaign data.
finops:
- has_sources: true
  method: derived
  name: Google Merchant Center Finops
  primary_unit: ''
  service_category: ''
  slug: google-merchant-center-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-merchant-center.png
jsonld:
- class_count: 120
  name: Google Merchant Center Context
  property_count: 358
  slug: google-merchant-center-context
layout: provider
modified: '2026-05-19'
name: Google Merchant Center
nav: Providers
network: true
overview: 'Google Merchant Center publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Accounts API, Issueresolution API, and Terms Of Service API. Tagged areas include E-Commerce, Google Shopping, Inventory, Merchant Center, and Product.


  The Google Merchant Center catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Google Merchant Center''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 39 more developer resources.'
plans:
- name: Google Merchant Center Plans Pricing
  plan_count: 1
  slug: google-merchant-center-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Google Merchant Center Rate Limits
  slug: google-merchant-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Merchant Center — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-merchant-center-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Merchant Center API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 8
  slug: google-merchant-center-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Google Merchant Center API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 5
  slug: google-merchant-center-spectral-rules
scopes:
- name: Google Merchant Center Scopes
  scope_count: 1
  slug: google-merchant-center-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.61
  coverage:
    artifact_dirs: 43
    catalog_earned: 73.2
    catalog_earned_first_party: 8.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 45.3
    discoverability: 89.3
    operational_transparency: 64.3
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/google-merchant-center/google-merchant-center-2026-06-20T182216.png
security:
- kind: authentication
  name: Google Merchant Center Authentication
  slug: google-merchant-center-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Merchant Center Domain Security
  slug: google-merchant-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Merchant Center Vulnerability Disclosure
  slug: google-merchant-center-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-merchant-center
tags:
- E-Commerce
- Google Shopping
- Inventory
- Merchant Center
- Product
- Promotions
- Shopping
website: https://www.google.com/
---
