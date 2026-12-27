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
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Microsoft Azure Advisor Agentic Access
  operation_count: 27
  slug: microsoft-azure-advisor-agentic-access
  summary_line: 27 operations · 10 acting
api_count: 1
apis:
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: Operations operations
  name: Microsoft Azure Advisor Operations API
  slug: microsoft-azure-advisor-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdvisorScoreEntities API from Microsoft Azure Advisor — 2 operation(s) for advisorscoreentities.
  name: Microsoft Azure Advisor Advisor Score Entities API
  slug: microsoft-azure-advisor-advisorscoreentities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MetadataEntities API from Microsoft Azure Advisor — 2 operation(s) for metadataentities.
  name: Microsoft Azure Advisor Metadata Entities API
  slug: microsoft-azure-advisor-metadataentities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResiliencyReviews API from Microsoft Azure Advisor — 2 operation(s) for resiliencyreviews.
  name: Microsoft Azure Advisor Resiliency Reviews API
  slug: microsoft-azure-advisor-resiliencyreviews-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ResourceRecommendationBases API from Microsoft Azure Advisor — 3 operation(s) for resourcerecommendationbases.
  name: Microsoft Azure Advisor Resource Recommendation Bases API
  slug: microsoft-azure-advisor-resourcerecommendationbases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Microsoft Azure Advisor — 8 operation(s) for subscriptions.
  name: Microsoft Azure Advisor Subscriptions API
  slug: microsoft-azure-advisor-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SuppressionContracts API from Microsoft Azure Advisor — 1 operation(s) for suppressioncontracts.
  name: Microsoft Azure Advisor Suppression Contracts API
  slug: microsoft-azure-advisor-suppressioncontracts-api
artifact_total: 42
collections:
- collection_type: open
  name: Azure Advisor REST Operations API
  slug: open-microsoft-azure-advisor-operations-api
- collection_type: open
  name: Azure Advisor REST Operations Recommendations API
  slug: open-microsoft-azure-advisor-recommendations-api
- collection_type: open
  name: Azure Advisor REST API
  slug: open-microsoft-azure-advisor
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-advisor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-advisor/changelog/microsoft-azure-advisor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-advisor-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/lifecycle/microsoft-azure-advisor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-advisor-lifecycle.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/advisor/advisor-get-started
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/rules/microsoft-azure-advisor-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-advisor-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/json-ld/microsoft-azure-advisor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-advisor-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/vocabulary/microsoft-azure-advisor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-advisor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/data-model/microsoft-azure-advisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-advisor-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-advisor/cli/microsoft-azure-advisor-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-advisor-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/conventions/microsoft-azure-advisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-advisor-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/errors/microsoft-azure-advisor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-advisor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-advisor/conformance/microsoft-azure-advisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-advisor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-advisor/llms/microsoft-azure-advisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-advisor-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-advisor/well-known/microsoft-azure-advisor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-advisor-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-advisor/well-known/microsoft-azure-advisor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-advisor-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-advisor/hosts/microsoft-azure-advisor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-advisor-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-advisor/vendors/microsoft-azure-advisor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-advisor-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-advisor/packages/microsoft-azure-advisor-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-advisor-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azuredevcommunityblog
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-advisor/security/microsoft-azure-advisor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-advisor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-advisor/security/microsoft-azure-advisor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-advisor-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-advisor/plans/microsoft-azure-advisor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-advisor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-advisor/rate-limits/microsoft-azure-advisor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-advisor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-advisor/finops/microsoft-azure-advisor-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-advisor-finops.yml
- group: company
  title: ''
  type: Website
  url: https://microsoft.com
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-advisor/agentic-access/microsoft-azure-advisor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-advisor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-advisor/security/microsoft-azure-advisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-advisor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-advisor/authentication/microsoft-azure-advisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-advisor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-advisor/scopes/microsoft-azure-advisor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-advisor-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/advisor/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-advisor/terms/microsoft-azure-advisor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-advisor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-advisor/eligibility/microsoft-azure-advisor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-advisor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-advisor/ai-preferences/microsoft-azure-advisor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-advisor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-advisor/data-license/microsoft-azure-advisor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-advisor-data-license.yml
created: '2026-03-13'
description: Microsoft Azure Advisor is a personalized cloud consultant that helps you follow best practices to optimize your Azure deployments. It analyzes your resource configuration and usage telemetry, then recommends solutions to improve the cost effectiveness, performance, reliability, security, and operational excellence of your Azure resources.
finops:
- has_sources: true
  method: derived
  name: Microsoft Azure Advisor Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-advisor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-advisor.png
json_schemas:
- name: advisorScoreEntity
  property_count: 5
  slug: microsoft-azure-advisor-advisor-score-entity
- name: AdvisorScoreResponse
  property_count: 1
  slug: microsoft-azure-advisor-advisor-score-response
- name: ConfigData
  property_count: 5
  slug: microsoft-azure-advisor-config-data
- name: ConfigurationListResult
  property_count: 2
  slug: microsoft-azure-advisor-configuration-list-result
- name: MetadataEntityListResult
  property_count: 2
  slug: microsoft-azure-advisor-metadata-entity-list-result
- name: MetadataEntity
  property_count: 5
  slug: microsoft-azure-advisor-metadata-entity
- name: OperationList
  property_count: 2
  slug: microsoft-azure-advisor-operation-list
- name: PredictionRequest
  property_count: 1
  slug: microsoft-azure-advisor-prediction-request
- name: PredictionResponse
  property_count: 1
  slug: microsoft-azure-advisor-prediction-response
- name: RecommendationPatchPayload
  property_count: 1
  slug: microsoft-azure-advisor-recommendation-patch-payload
- name: resiliencyReviewCollection
  property_count: 2
  slug: microsoft-azure-advisor-resiliency-review-collection
- name: resiliencyReview
  property_count: 5
  slug: microsoft-azure-advisor-resiliency-review
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-advisor-resource-list
- name: ResourceRecommendationBaseListResult
  property_count: 2
  slug: microsoft-azure-advisor-resource-recommendation-base-list-result
- name: ResourceRecommendationBase
  property_count: 5
  slug: microsoft-azure-advisor-resource-recommendation-base
- name: Resource
  property_count: 6
  slug: microsoft-azure-advisor-resource
- name: SuppressionContractListResult
  property_count: 2
  slug: microsoft-azure-advisor-suppression-contract-list-result
- name: SuppressionContract
  property_count: 5
  slug: microsoft-azure-advisor-suppression-contract
jsonld:
- class_count: 5
  name: Microsoft Azure Advisor Context
  property_count: 11
  slug: microsoft-azure-advisor-context
layout: provider
modified: '2026-09-16'
name: Microsoft Azure Advisor
nav: Providers
network: true
overview: 'Microsoft Azure Advisor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Operations API, Advisor Score Entities API, Metadata Entities API, and 4 more. Tagged areas include Advisor, Best Practices, Cost Optimization, Microsoft Azure, and Optimization.


  The Microsoft Azure Advisor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Azure Advisor''s developer surface includes changelog, getting-started guide, CLI, engineering blog, authentication, developer portal, documentation, and 39 more developer resources.'
plans:
- name: Microsoft Azure Advisor Plans Pricing
  plan_count: 0
  slug: microsoft-azure-advisor-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 6
  name: Microsoft Azure Advisor Rate Limits
  slug: microsoft-azure-advisor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Microsoft Azure Advisor API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: microsoft-azure-advisor-rules
scopes:
- name: Microsoft Azure Advisor Scopes
  scope_count: 1
  slug: microsoft-azure-advisor-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.5
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 62.2
    developer_ergonomics: 73.8
    discoverability: 85.7
    operational_transparency: 71.4
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-azure-advisor/microsoft-azure-advisor-2026-06-20T185354.png
security:
- kind: authentication
  name: Microsoft Azure Advisor Authentication
  slug: microsoft-azure-advisor-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Azure Advisor Domain Security
  slug: microsoft-azure-advisor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Azure Advisor Vulnerability Disclosure
  slug: microsoft-azure-advisor-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Azure Advisor Trust Center
  slug: microsoft-azure-advisor-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: microsoft-azure-advisor-check-advisor-score
  slug: microsoft-azure-advisor-check-advisor-score
  url: https://artifacts.apis.io/microsoft-azure-advisor/skills/microsoft-azure-advisor-check-advisor-score.md
- name: microsoft-azure-advisor-review-recommendations
  slug: microsoft-azure-advisor-review-recommendations
  url: https://artifacts.apis.io/microsoft-azure-advisor/skills/microsoft-azure-advisor-review-recommendations.md
- name: microsoft-azure-advisor-suppress-recommendation
  slug: microsoft-azure-advisor-suppress-recommendation
  url: https://artifacts.apis.io/microsoft-azure-advisor/skills/microsoft-azure-advisor-suppress-recommendation.md
slug: microsoft-azure-advisor
tags:
- Advisor
- Best Practices
- Cost Optimization
- Microsoft Azure
- Optimization
- Recommendations
website: https://microsoft.com
---
