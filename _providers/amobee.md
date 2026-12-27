---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Amobee Agentic Access
  operation_count: 19
  slug: amobee-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- description: REST API for managing cross-channel advertising campaigns including advertisers, insertion orders, line items, packages, creatives, and ads across programmatic channels. Authentication uses OAuth2 cli
  name: Amobee Campaign API
  slug: amobee-campaign-api
- baseURL: https://services.amobee.com/campaign/v3/api
  baseurl_source: declared
  description: The env-vars-test-controller API from Amobee — 1 operation(s) for env-vars-test-controller.
  name: Amobee Env Vars Test Controller API
  phrasing_intents:
  - id: getVars
    intent: Get the test environment variables
    question: What environment variables are set for the test environment?
  phrasing_ops: 1
  slug: amobee-env-vars-test-controller-api
- baseURL: https://services.amobee.com/campaign/v3/api
  baseurl_source: declared
  description: The gateway-swagger-controller API from Amobee — 2 operation(s) for gateway-swagger-controller.
  name: Amobee Gateway Swagger Controller API
  phrasing_intents:
  - id: swaggerResources
    intent: List the API's Swagger resources
    question: Which Swagger resources does the API expose?
  - id: swaggerResources_2
    intent: Update the Swagger resources
    question: How do I update the Swagger resource definitions?
  - id: swaggerResources_1
    intent: Create Swagger resources
    question: How do I add new Swagger resource definitions?
  - id: swaggerResources_3
    intent: Delete the Swagger resources
    question: How do I remove the Swagger resource definitions?
  - id: swaggerResources_6
    intent: Get allowed methods for the Swagger resources
    question: Which HTTP methods does the Swagger resources endpoint accept?
  - id: swaggerResources_5
    intent: Check the Swagger resources
    question: Is there a Swagger resource definition?
  - id: swaggerResources_4
    intent: Patch the Swagger resources
    question: Can I partially update the Swagger resource definitions?
  - id: swaggerConfig
    intent: Get the API's Swagger configuration
    question: What Swagger configuration does the API use?
  phrasing_ops: 14
  slug: amobee-gateway-swagger-controller-api
- baseURL: https://services.amobee.com/campaign/v3/api
  baseurl_source: declared
  description: The health-check API from Amobee — 1 operation(s) for health-check.
  name: Amobee Health Check API
  phrasing_intents:
  - id: getAppname
    intent: Get the app name from the health check
    question: What app name is the health check endpoint reporting?
  phrasing_ops: 1
  slug: amobee-health-check-api
- baseURL: https://services.amobee.com/campaign/v3/api
  baseurl_source: declared
  conformant_ops: 0
  description: The ip-controller API from Amobee — 1 operation(s) for ip-controller.
  name: Amobee Ip Controller API
  phrasing_intents:
  - id: get
    intent: Get the IP address controller
    question: What does the IP address controller return?
  phrasing_ops: 1
  slug: amobee-ip-controller-api
- baseURL: https://services.amobee.com/campaign/v3/api
  baseurl_source: declared
  conformant_ops: 0
  description: The tcf-disclosure-controller API from Amobee — 2 operation(s) for tcf-disclosure-controller.
  name: Amobee Tcf Disclosure Controller API
  phrasing_intents:
  - id: getTCFDisclosure
    intent: Get the TCF disclosure file
    question: Where is the TCF disclosure file?
  - id: getTCFDisclosure_1
    intent: Get the TCF disclosure file (legacy endpoint)
    question: Is there an older endpoint that returns the TCF disclosure?
  phrasing_ops: 2
  slug: amobee-tcf-disclosure-controller-api
artifact_total: 18
collections:
- collection_type: open
  name: OpenAPI definition
  slug: open-amobee-services
common:
- group: agent
  href: https://artifacts.apis.io/amobee/agentic-access/amobee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amobee-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/amobee/rules/amobee-rules.yml
  title: ''
  type: Spectral
  url: rules/amobee-rules.yml
- group: design
  href: https://artifacts.apis.io/amobee/json-ld/amobee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amobee-context.jsonld
- group: design
  href: https://artifacts.apis.io/amobee/vocabulary/amobee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amobee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amobee/data-model/amobee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amobee-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amobee/lifecycle/amobee-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amobee-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/amobee/hosts/amobee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amobee-hosts.yml
- group: build
  href: https://artifacts.apis.io/amobee/integrations/amobee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amobee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amobee/vendors/amobee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amobee-vendors.yml
- group: build
  href: https://artifacts.apis.io/amobee/packages/amobee-packages.yml
  title: ''
  type: SDKs
  url: packages/amobee-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.amobee.com/trust/ccpa/
- group: company
  title: ''
  type: Blog
  url: https://www.amobee.com/blog/moving-forward/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amobee.com/trust/master-service-terms/schedule-a/
- group: auth
  href: https://artifacts.apis.io/amobee/security/amobee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amobee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amobee/security/amobee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amobee-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/amobee/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/amobee/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/amobee/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amobee.com/trust/master-service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amobee.com/trust/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.amobee.com/
- group: start
  title: ''
  type: Login
  url: https://platform.amobee.com/app/account/index.htm
- group: auth
  href: https://artifacts.apis.io/amobee/security/amobee-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amobee-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/amobee/well-known/amobee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amobee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amobee/well-known/amobee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amobee-security.txt
- group: design
  href: https://artifacts.apis.io/amobee/conventions/amobee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amobee-conventions.yml
- group: design
  href: https://artifacts.apis.io/amobee/errors/amobee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amobee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amobee/lifecycle/amobee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amobee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amobee/conformance/amobee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amobee-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amobee/conformance/amobee-conformance.yml
  title: ''
  type: Compliance
  url: conformance/amobee-conformance.yml
- group: build
  href: https://artifacts.apis.io/amobee/packages/amobee-packages.yml
  title: ''
  type: Packages
  url: packages/amobee-packages.yml
- group: other
  href: https://artifacts.apis.io/amobee/overlays/amobee-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amobee-services-overlay.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Amobee
- group: commercial
  href: https://artifacts.apis.io/amobee/terms/amobee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amobee-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/amobee/ai-preferences/amobee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amobee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amobee/data-license/amobee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amobee-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Amobee is now operated as Nexxen and its developer surface went with the rebrand — the Platform API reference at services.amobee.com/campaign/v3/doc/ returns 404 while the OAuth token endpoint and DSP console still serve existing customers, and the remaining reference lives in a Zendesk help center that refuses anonymous requests (403, Help Center API 401).
  evidence:
  - status: 404
    url: https://services.amobee.com/campaign/v3/doc/
  - status: 403
    url: https://help.amobee.com/hc/en-us
  - status: 401
    url: https://help.amobee.com/api/v2/help_center/en-us/categories.json
  - status: 405
    url: https://services.amobee.com/accounts/v1/api/token
  - status: 200
    url: https://services.amobee.com/v3/api-docs
  reason: customer-only-docs
  state: gated
created: '2026-06-13'
description: Amobee (now Nexxen) is a digital advertising platform offering REST APIs for managing cross-channel programmatic campaigns, audience targeting, data management, and advertising analytics. The platform enables advertisers and agencies to plan, activate, and measure media across display, video, mobile, social, and TV channels through a unified DSP.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amobee.png
json_schemas:
- name: IpResponse
  property_count: 4
  slug: amobee-ip-response
- name: SwaggerResource
  property_count: 3
  slug: amobee-swagger-resource
jsonld:
- class_count: 5
  name: Amobee Context
  property_count: 58
  slug: amobee-context
layout: provider
modified: '2026-08-12'
name: Amobee
nav: Providers
network: true
overview: 'Amobee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Env Vars Test Controller API, Gateway Swagger Controller API, Health Check API, and 3 more. Tagged areas include Digital Advertising, DSP, Programmatic, Campaign Management, and Audience Targeting.


  The Amobee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amobee''s developer surface includes engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Amobee API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: amobee-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 65.2
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amobee/amobee-2026-06-20T171938.png
security:
- kind: authentication
  name: Amobee Authentication
  slug: amobee-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Amobee Domain Security
  slug: amobee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amobee Vulnerability Disclosure
  slug: amobee-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: amobee
tags:
- Digital Advertising
- DSP
- Programmatic
- Campaign Management
- Audience Targeting
- Data Management Platform
- AdTech
- Samsung Ads
website: https://www.amobee.com/
---
