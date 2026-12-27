---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Google Content API for Shopping Agentic Access
  operation_count: 7
  slug: google-shopping-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://shoppingcontent.googleapis.com/content/v2.1
  baseurl_source: declared
  description: Manage merchant accounts
  name: Google Content API for Shopping Accounts API
  phrasing_intents:
  - id: css.accounts.get
    intent: Get a CSS account
    question: How do I look up a Shopping Content account by ID?
  - id: css.accounts.updateLabels
    intent: Update labels on CSS accounts
    question: How do I change the labels on a Merchant Center account?
  - id: css.accounts.listChildAccounts
    intent: List child accounts under a CSS account
    question: Which Merchant Center accounts sit under my CSS account?
  - id: css.accounts.cssProductInputs.delete
    intent: Delete a CSS Product input
    question: How do I remove a CSS Product input from my account?
  - id: css.accounts.cssProductInputs.patch
    intent: Update a CSS Product input
    question: How do I change the attributes of a CSS Product input?
  - id: css.accounts.cssProductInputs.insert
    intent: Upload a CSS Product input
    question: How do I upload a new product to my CSS Center account?
  - id: css.accounts.cssProducts.list
    intent: List processed CSS Products
    question: What processed products are in my CSS Center account?
  - id: css.accounts.cssProducts.get
    intent: Get a processed CSS Product
    question: How do I look up a processed product in my CSS Center account?
  phrasing_ops: 13
  slug: google-shopping-accounts-api
artifact_total: 23
collections:
- collection_type: postman
  name: Google Content API for Shopping Accounts API
  slug: postman-google-shopping-accounts-api
- collection_type: postman
  name: Google Content API for Shopping Accounts Datafeeds API
  slug: postman-google-shopping-datafeeds-api
- collection_type: postman
  name: Google Content API for Shopping Accounts Orders API
  slug: postman-google-shopping-orders-api
- collection_type: postman
  name: Google Content API for Shopping Accounts Products API
  slug: postman-google-shopping-products-api
- collection_type: open
  name: Google Content API for Shopping Accounts API
  slug: open-google-shopping-accounts-api
- collection_type: open
  name: Google Content API for Shopping Accounts Datafeeds API
  slug: open-google-shopping-datafeeds-api
- collection_type: open
  name: Google Content API for Shopping Accounts Orders API
  slug: open-google-shopping-orders-api
- collection_type: open
  name: Google Content API for Shopping Accounts Products API
  slug: open-google-shopping-products-api
- collection_type: open
  name: Google Content API for Shopping
  slug: open-openapi
common:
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S67443197:1794453674646651
- group: design
  href: https://artifacts.apis.io/google-shopping/rules/google-shopping-rules.yml
  title: ''
  type: Spectral
  url: rules/google-shopping-rules.yml
- group: design
  href: https://artifacts.apis.io/google-shopping/rules/google-shopping-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-shopping-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-shopping/json-ld/google-shopping-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-shopping-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-shopping/vocabulary/google-shopping-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-shopping-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-shopping/data-model/google-shopping-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-shopping-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/merchant/api/latest-updates
- group: design
  href: https://artifacts.apis.io/google-shopping/lifecycle/google-shopping-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-shopping-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-shopping/errors/google-shopping-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-shopping-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-shopping/conformance/google-shopping-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-shopping-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-shopping/llms/google-shopping-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-shopping-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-shopping/well-known/google-shopping-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-shopping-security.txt
- group: agent
  href: https://artifacts.apis.io/google-shopping/well-known/google-shopping-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-shopping-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-shopping/hosts/google-shopping-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-shopping-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-shopping/integrations/google-shopping-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-shopping-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/google-shopping/scopes/google-shopping-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-shopping-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-shopping/authentication/google-shopping-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-shopping-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-shopping/plans/google-shopping-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-shopping-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-shopping/rate-limits/google-shopping-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-shopping-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-shopping/finops/google-shopping-finops.yml
  title: ''
  type: FinOps
  url: finops/google-shopping-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-shopping/capabilities/google-shopping-capability-edges.yml
  title: Google Content API for Shopping Business Capability Map
  type: CapabilityMap
  url: capabilities/google-shopping-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-content-api-for-shopping/overview
- group: agent
  href: https://artifacts.apis.io/google-shopping/agentic-access/google-shopping-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-shopping-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-shopping/security/google-shopping-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-shopping-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-shopping/security/google-shopping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-shopping-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-shopping
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/shopping-content
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/shopping-content/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/shopping-content
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/shopping-content/guides/how-tos/authorizing
- group: commercial
  title: ''
  type: Pricing
  url: https://support.google.com/merchants/answer/188493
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
- group: commercial
  href: https://artifacts.apis.io/google-shopping/terms/google-shopping-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-shopping-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-shopping/privacy/google-shopping-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-shopping-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-shopping/eligibility/google-shopping-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-shopping-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-shopping/data-license/google-shopping-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-shopping-data-license.yml
created: '2026-03-13'
description: The Content API for Shopping allows apps to interact directly with the Google Merchant Center platform, enabling management of product listings, account information, data feeds, inventory, orders, and promotions. It provides programmatic access to create, update, and delete products, manage shipping and tax settings, handle order workflows, and access reporting data for Google Shopping.
finops:
- has_sources: true
  method: derived
  name: Google Content API for Shopping Finops
  primary_unit: ''
  service_category: ''
  slug: google-shopping-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-shopping.png
json_schemas:
- name: Google Content API for Shopping Schema
  property_count: 0
  slug: google-shopping
jsonld:
- class_count: 24
  name: Google Shopping Context
  property_count: 117
  slug: google-shopping-context
- class_count: 0
  name: Google Shopping Context
  property_count: 11
  slug: google-shopping
layout: provider
modified: '2026-11-11'
name: Google Content API for Shopping
nav: Providers
network: true
overview: 'Google Content API for Shopping is listed with 1 API on the [APIs.io](https://apis.io/) network: Accounts API. Tagged areas include E-Commerce, Google Shopping, Merchant Center, Product Listings, and Retail.


  The Google Content API for Shopping catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Content API for Shopping''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 35 more developer resources.'
plans:
- name: Google Content API for Shopping Plans Pricing
  plan_count: 1
  slug: google-shopping-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Google Content API for Shopping Rate Limits
  slug: google-shopping-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Content API for Shopping — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-shopping-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Content API for Shopping API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: google-shopping-rules
scopes:
- name: Google Content API for Shopping Scopes
  scope_count: 1
  slug: google-shopping-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.58
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 50.0
    discoverability: 83.9
    operational_transparency: 38.1
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-shopping/google-shopping-2026-06-20T182233.png
security:
- kind: authentication
  name: Google Content API for Shopping Authentication
  slug: google-shopping-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Content API for Shopping Domain Security
  slug: google-shopping-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Content API for Shopping Vulnerability Disclosure
  slug: google-shopping-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-shopping
tags:
- E-Commerce
- Google Shopping
- Merchant Center
- Product Listings
- Retail
- Shopping
website: https://www.google.com/
---
