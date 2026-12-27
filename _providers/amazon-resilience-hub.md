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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 1
  name: Amazon Resilience Hub Agentic Access
  operation_count: 136
  slug: amazon-resilience-hub-agentic-access
  summary_line: 136 operations · 80 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: Create and manage Resilience Hub applications.
  name: Amazon Resilience Hub Applications API
  slug: amazon-resilience-hub-applications-api
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: Run and retrieve resilience assessments.
  name: Amazon Resilience Hub Assessments API
  slug: amazon-resilience-hub-assessments-api
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: Retrieve alarm, SOP, and test recommendations.
  name: Amazon Resilience Hub Recommendations API
  slug: amazon-resilience-hub-recommendations-api
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: Define RTO and RPO targets for applications.
  name: Amazon Resilience Hub Resiliency Policies API
  slug: amazon-resilience-hub-resiliency-policies-api
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: Map and import resources into app versions.
  name: Amazon Resilience Hub Resource Management API
  slug: amazon-resilience-hub-resource-management-api
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: Manage resource tags.
  name: Amazon Resilience Hub Tags API
  slug: amazon-resilience-hub-tags-api
- baseURL: https://resiliencehub.amazonaws.com
  baseurl_source: declared
  description: The Resilience Hub Operations API from Amazon Resilience Hub — 41 operation(s) for resilience hub operations.
  name: Amazon Resilience Hub Resilience Hub Operations API
  slug: amazon-resilience-hub-operations-api
artifact_total: 66
collections:
- collection_type: open
  name: Amazon Resilience Hub Applications API
  slug: open-amazon-resilience-hub-applications-api
- collection_type: open
  name: Amazon Resilience Hub Applications Assessments API
  slug: open-amazon-resilience-hub-assessments-api
- collection_type: open
  name: Amazon Resilience Hub Applications Recommendations API
  slug: open-amazon-resilience-hub-recommendations-api
- collection_type: open
  name: Amazon Resilience Hub Applications Resiliency Policies API
  slug: open-amazon-resilience-hub-resiliency-policies-api
- collection_type: open
  name: Amazon Resilience Hub Applications Resource Management API
  slug: open-amazon-resilience-hub-resource-management-api
- collection_type: open
  name: Amazon Resilience Hub Applications Tags API
  slug: open-amazon-resilience-hub-tags-api
- collection_type: open
  name: Amazon Resilience Hub
  slug: open-amazon-resilience-hub
common:
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/rules/amazon-resilience-hub-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-resilience-hub-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/json-ld/amazon-resilience-hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-resilience-hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/vocabulary/amazon-resilience-hub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-resilience-hub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/data-model/amazon-resilience-hub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-resilience-hub-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-resilience-hub/cli/amazon-resilience-hub-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-resilience-hub-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/conventions/amazon-resilience-hub-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-resilience-hub-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/conventions/amazon-resilience-hub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-resilience-hub-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/lifecycle/amazon-resilience-hub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-resilience-hub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/errors/amazon-resilience-hub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-resilience-hub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-resilience-hub/conformance/amazon-resilience-hub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-resilience-hub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-resilience-hub/llms/amazon-resilience-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-resilience-hub-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-resilience-hub/well-known/amazon-resilience-hub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-resilience-hub-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-resilience-hub/well-known/amazon-resilience-hub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-resilience-hub-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-resilience-hub/hosts/amazon-resilience-hub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-resilience-hub-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-resilience-hub/vendors/amazon-resilience-hub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-resilience-hub-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-resilience-hub/packages/amazon-resilience-hub-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-resilience-hub-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-resilience-hub/packages/amazon-resilience-hub-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-resilience-hub-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-resilience-hub/plans/amazon-resilience-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-resilience-hub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-resilience-hub/rate-limits/amazon-resilience-hub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-resilience-hub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-resilience-hub/finops/amazon-resilience-hub-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-resilience-hub-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-resilience-hub/agentic-access/amazon-resilience-hub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-resilience-hub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resilience-hub/security/amazon-resilience-hub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-resilience-hub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resilience-hub/security/amazon-resilience-hub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-resilience-hub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resilience-hub/security/amazon-resilience-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-resilience-hub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-resilience-hub/authentication/amazon-resilience-hub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-resilience-hub-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/resilience-hub/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/resilience-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/resilience-hub/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/resiliencehub/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-resilience-hub/terms/amazon-resilience-hub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-resilience-hub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-resilience-hub/privacy/amazon-resilience-hub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-resilience-hub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-resilience-hub/compliance/amazon-resilience-hub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-resilience-hub-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-resilience-hub/ai-preferences/amazon-resilience-hub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-resilience-hub-ai-preferences.yml
created: '2026-03-16'
description: AWS Resilience Hub provides a central place to define, validate, and track the resilience of your AWS applications. It assesses your application against your Recovery Time Objective (RTO) and Recovery Point Objective (RPO) targets and provides actionable recommendations to improve resilience.
finops:
- has_sources: true
  method: derived
  name: Amazon Resilience Hub Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-resilience-hub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-resilience-hub.png
json_schemas:
- name: AddDraftAppVersionResourceMappingsRequest
  property_count: 2
  slug: amazon-resilience-hub-add-draft-app-version-resource-mappings-request
- name: AddDraftAppVersionResourceMappingsResponse
  property_count: 3
  slug: amazon-resilience-hub-add-draft-app-version-resource-mappings-response
- name: CreateAppRequest
  property_count: 9
  slug: amazon-resilience-hub-create-app-request
- name: CreateAppVersionResourceRequest
  property_count: 10
  slug: amazon-resilience-hub-create-app-version-resource-request
- name: CreateRecommendationTemplateRequest
  property_count: 8
  slug: amazon-resilience-hub-create-recommendation-template-request
- name: CreateResiliencyPolicyRequest
  property_count: 7
  slug: amazon-resilience-hub-create-resiliency-policy-request
- name: DeleteAppRequest
  property_count: 3
  slug: amazon-resilience-hub-delete-app-request
- name: DescribeAppAssessmentRequest
  property_count: 1
  slug: amazon-resilience-hub-describe-app-assessment-request
- name: DescribeAppAssessmentResponse
  property_count: 1
  slug: amazon-resilience-hub-describe-app-assessment-response
- name: DescribeResiliencyPolicyRequest
  property_count: 1
  slug: amazon-resilience-hub-describe-resiliency-policy-request
- name: GetDependencyInsightsResponse
  property_count: 6
  slug: amazon-resilience-hub-get-dependency-insights-response
- name: ImportResourcesToDraftAppVersionRequest
  property_count: 5
  slug: amazon-resilience-hub-import-resources-to-draft-app-version-request
- name: ImportResourcesToDraftAppVersionResponse
  property_count: 6
  slug: amazon-resilience-hub-import-resources-to-draft-app-version-response
- name: ListAlarmRecommendationsRequest
  property_count: 3
  slug: amazon-resilience-hub-list-alarm-recommendations-request
- name: ListAlarmRecommendationsResponse
  property_count: 2
  slug: amazon-resilience-hub-list-alarm-recommendations-response
- name: ListAppAssessmentsRequest
  property_count: 8
  slug: amazon-resilience-hub-list-app-assessments-request
- name: ListAppAssessmentsResponse
  property_count: 2
  slug: amazon-resilience-hub-list-app-assessments-response
- name: ListAppVersionsRequest
  property_count: 5
  slug: amazon-resilience-hub-list-app-versions-request
- name: ListAppsRequest
  property_count: 8
  slug: amazon-resilience-hub-list-apps-request
- name: ListResiliencyPoliciesRequest
  property_count: 3
  slug: amazon-resilience-hub-list-resiliency-policies-request
- name: ListResiliencyPoliciesResponse
  property_count: 2
  slug: amazon-resilience-hub-list-resiliency-policies-response
- name: ListSopRecommendationsRequest
  property_count: 3
  slug: amazon-resilience-hub-list-sop-recommendations-request
- name: ListSopRecommendationsResponse
  property_count: 2
  slug: amazon-resilience-hub-list-sop-recommendations-response
- name: ListSuggestedResiliencyPoliciesRequest
  property_count: 2
  slug: amazon-resilience-hub-list-suggested-resiliency-policies-request
- name: ListSuggestedResiliencyPoliciesResponse
  property_count: 2
  slug: amazon-resilience-hub-list-suggested-resiliency-policies-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-resilience-hub-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-resilience-hub-list-tags-for-resource-response
- name: ListTestRecommendationsRequest
  property_count: 3
  slug: amazon-resilience-hub-list-test-recommendations-request
- name: ListTestRecommendationsResponse
  property_count: 2
  slug: amazon-resilience-hub-list-test-recommendations-response
- name: PublishAppVersionRequest
  property_count: 2
  slug: amazon-resilience-hub-publish-app-version-request
- name: PublishAppVersionResponse
  property_count: 4
  slug: amazon-resilience-hub-publish-app-version-response
- name: RemoveDraftAppVersionResourceMappingsRequest
  property_count: 7
  slug: amazon-resilience-hub-remove-draft-app-version-resource-mappings-request
- name: ResiliencehubTagResourceRequest
  property_count: 2
  slug: amazon-resilience-hub-resiliencehub-tag-resource-request
- name: ResiliencehubUntagResourceRequest
  property_count: 2
  slug: amazon-resilience-hub-resiliencehub-untag-resource-request
- name: ResolveAppVersionResourcesRequest
  property_count: 2
  slug: amazon-resilience-hub-resolve-app-version-resources-request
- name: ResolveAppVersionResourcesResponse
  property_count: 4
  slug: amazon-resilience-hub-resolve-app-version-resources-response
- name: StartAppAssessmentRequest
  property_count: 5
  slug: amazon-resilience-hub-start-app-assessment-request
- name: StartAppAssessmentResponse
  property_count: 1
  slug: amazon-resilience-hub-start-app-assessment-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-resilience-hub-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-resilience-hub-untag-resource-request
- name: UpdateAppRequest
  property_count: 7
  slug: amazon-resilience-hub-update-app-request
- name: UpdateAppVersionResourceRequest
  property_count: 10
  slug: amazon-resilience-hub-update-app-version-resource-request
jsonld:
- class_count: 120
  name: Amazon Resilience Hub Context
  property_count: 185
  slug: amazon-resilience-hub-context
layout: provider
modified: '2026-05-19'
name: Amazon Resilience Hub
nav: Providers
network: true
overview: 'Amazon Resilience Hub is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Applications API, Assessments API, Recommendations API, and 4 more. Tagged areas include Amazon Web Services, Disaster Recovery, High Availability, and Resilience.


  The Amazon Resilience Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon Resilience Hub''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, developer console, and 39 more developer resources.'
plans:
- name: Amazon Resilience Hub Plans Pricing
  plan_count: 3
  slug: amazon-resilience-hub-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Amazon Resilience Hub Rate Limits
  slug: amazon-resilience-hub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Resilience Hub API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-resilience-hub-rules
score:
  band: exemplar
  composite: 70.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.14
  coverage:
    artifact_dirs: 40
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 69.8
    discoverability: 82.1
    operational_transparency: 35.7
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-resilience-hub/amazon-resilience-hub-2026-06-20T171808.png
security:
- kind: authentication
  name: Amazon Resilience Hub Authentication
  slug: amazon-resilience-hub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Resilience Hub Domain Security
  slug: amazon-resilience-hub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Resilience Hub Vulnerability Disclosure
  slug: amazon-resilience-hub-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Resilience Hub Trust Center
  slug: amazon-resilience-hub-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-resilience-hub
tags:
- Amazon Web Services
- Disaster Recovery
- High Availability
- Resilience
website: https://aws.amazon.com/resilience-hub/
---
