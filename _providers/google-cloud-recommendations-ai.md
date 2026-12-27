---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 5
  name: Google Cloud Recommendations AI Agentic Access
  operation_count: 141
  slug: google-cloud-recommendations-ai-agentic-access
  summary_line: 141 operations · 84 acting · 5 human-in-the-loop
api_count: 6
apis:
- baseURL: https://recommender.googleapis.com
  baseurl_source: declared
  description: The BillingAccounts API from Google Cloud Recommendations AI — 11 operation(s) for billingaccounts.
  name: Google Cloud Recommendations AI Billing Accounts API
  slug: google-cloud-recommendations-ai-billingaccounts-api
- baseURL: https://recommender.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud Recommendations AI — 9 operation(s) for folders.
  name: Google Cloud Recommendations AI Folders API
  slug: google-cloud-recommendations-ai-folders-api
- baseURL: https://recommender.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud Recommendations AI — 11 operation(s) for organizations.
  name: Google Cloud Recommendations AI Organizations API
  slug: google-cloud-recommendations-ai-organizations-api
- baseURL: https://recommendationengine.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Recommendations AI — 84 operation(s) for projects.
  name: Google Cloud Recommendations AI Projects API
  slug: google-cloud-recommendations-ai-projects-api
artifact_total: 39
collections:
- collection_type: open
  name: Google Cloud Recommendations AI Projects API
  slug: open-google-cloud-recommendations-ai-projects-api
- collection_type: open
  name: Google Cloud Recommendations AI API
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1942239337:1794450191118888
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/rules/google-cloud-recommendations-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-recommendations-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/rules/google-cloud-recommendations-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-recommendations-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/json-ld/google-cloud-recommendations-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-recommendations-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/vocabulary/google-cloud-recommendations-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-recommendations-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/data-model/google-cloud-recommendations-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-recommendations-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/changelog/google-cloud-recommendations-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-recommendations-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/conventions/google-cloud-recommendations-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-recommendations-ai-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/lifecycle/google-cloud-recommendations-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-recommendations-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/errors/google-cloud-recommendations-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-recommendations-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/conformance/google-cloud-recommendations-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-recommendations-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/llms/google-cloud-recommendations-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-recommendations-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/well-known/google-cloud-recommendations-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-recommendations-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/well-known/google-cloud-recommendations-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-recommendations-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/hosts/google-cloud-recommendations-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-recommendations-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/packages/google-cloud-recommendations-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-recommendations-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/packages/google-cloud-recommendations-ai-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-recommendations-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search
- group: auth
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/scopes/google-cloud-recommendations-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-recommendations-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/authentication/google-cloud-recommendations-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-recommendations-ai-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/plans/google-cloud-recommendations-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-recommendations-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/rate-limits/google-cloud-recommendations-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-recommendations-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/finops/google-cloud-recommendations-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-recommendations-ai-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/agentic-access/google-cloud-recommendations-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-recommendations-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/security/google-cloud-recommendations-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-recommendations-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/security/google-cloud-recommendations-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-recommendations-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/recommendations-ai/docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/products/retail/pricing
- group: design
  href: https://artifacts.apis.io/google-cloud-recommendations-ai/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/reference/rest
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/ai-machine-learning
created: '2026-03-13'
description: Google Cloud Recommendations AI delivers personalized product recommendations at scale. It uses machine learning to understand customer behavior and product catalog data to generate highly relevant recommendations for retail and e-commerce use cases including product discovery, related items, and frequently bought together.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Recommendations AI Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-recommendations-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-recommendations-ai.png
json_schemas:
- name: Catalog Item
  property_count: 8
  slug: catalog-item
- name: GoogleApiHttpBody
  property_count: 3
  slug: google-cloud-recommendations-ai-google-api-http-body
- name: GoogleCloudRecommendationengineV1beta1CatalogItem
  property_count: 9
  slug: google-cloud-recommendations-ai-google-cloud-recommendationengine-v1beta1-catalog-item
- name: GoogleCloudRecommendationengineV1beta1PredictRequest
  property_count: 7
  slug: google-cloud-recommendations-ai-google-cloud-recommendationengine-v1beta1-predict-request
- name: GoogleCloudRecommendationengineV1beta1PurgeUserEventsRequest
  property_count: 2
  slug: google-cloud-recommendations-ai-google-cloud-recommendationengine-v1beta1-purge-user-events-request
- name: GoogleCloudRecommendationengineV1beta1UserEvent
  property_count: 6
  slug: google-cloud-recommendations-ai-google-cloud-recommendationengine-v1beta1-user-event
- name: GoogleCloudRecommenderV1Insight
  property_count: 12
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-insight
- name: GoogleCloudRecommenderV1InsightTypeConfig
  property_count: 7
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-insight-type-config
- name: GoogleCloudRecommenderV1ListRecommendationsResponse
  property_count: 2
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-list-recommendations-response
- name: GoogleCloudRecommenderV1MarkRecommendationClaimedRequest
  property_count: 2
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-mark-recommendation-claimed-request
- name: GoogleCloudRecommenderV1MarkRecommendationFailedRequest
  property_count: 2
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-mark-recommendation-failed-request
- name: GoogleCloudRecommenderV1MarkRecommendationSucceededRequest
  property_count: 2
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-mark-recommendation-succeeded-request
- name: GoogleCloudRecommenderV1Recommendation
  property_count: 13
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-recommendation
- name: GoogleCloudRecommenderV1RecommenderConfig
  property_count: 7
  slug: google-cloud-recommendations-ai-google-cloud-recommender-v1-recommender-config
- name: GoogleCloudRetailV2Model
  property_count: 15
  slug: google-cloud-recommendations-ai-google-cloud-retail-v2-model
- name: GoogleCloudRetailV2PredictRequest
  property_count: 7
  slug: google-cloud-recommendations-ai-google-cloud-retail-v2-predict-request
- name: GoogleCloudRetailV2Product
  property_count: 34
  slug: google-cloud-recommendations-ai-google-cloud-retail-v2-product
- name: GoogleCloudRetailV2SearchRequest
  property_count: 27
  slug: google-cloud-recommendations-ai-google-cloud-retail-v2-search-request
- name: GoogleCloudRetailV2ServingConfig
  property_count: 20
  slug: google-cloud-recommendations-ai-google-cloud-retail-v2-serving-config
- name: GoogleCloudRetailV2UserEvent
  property_count: 22
  slug: google-cloud-recommendations-ai-google-cloud-retail-v2-user-event
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-cloud-recommendations-ai-google-longrunning-operation
jsonld:
- class_count: 14
  name: context Context
  property_count: 0
  slug: context
- class_count: 120
  name: Google Cloud Recommendations Ai Context
  property_count: 271
  slug: google-cloud-recommendations-ai-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Recommendations AI
nav: Providers
network: true
overview: 'Google Cloud Recommendations AI publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing Accounts API, Folders API, Organizations API, and 1 more. Tagged areas include E-Commerce, Google Cloud, Machine Learning, Personalization, and Recommendations.


  The Google Cloud Recommendations AI catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Recommendations AI''s developer surface includes sandbox, changelog, authentication, getting-started guide, pricing, documentation, API reference, and 35 more developer resources.'
plans:
- name: Google Cloud Recommendations AI Plans Pricing
  plan_count: 3
  slug: google-cloud-recommendations-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 13
  name: Google Cloud Recommendations AI Rate Limits
  slug: google-cloud-recommendations-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Recommendations AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-recommendations-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud Recommendations AI API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-recommendations-ai-rules
scopes:
- name: Google Cloud Recommendations AI Scopes
  scope_count: 1
  slug: google-cloud-recommendations-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.74
  coverage:
    artifact_dirs: 32
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 78.6
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-cloud-recommendations-ai/google-cloud-recommendations-ai-2026-06-20T182129.png
security:
- kind: authentication
  name: Google Cloud Recommendations AI Authentication
  slug: google-cloud-recommendations-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Recommendations AI Domain Security
  slug: google-cloud-recommendations-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Recommendations AI Vulnerability Disclosure
  slug: google-cloud-recommendations-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-recommendations-ai
tags:
- E-Commerce
- Google Cloud
- Machine Learning
- Personalization
- Recommendations
- Retail
website: https://www.google.com/
---
