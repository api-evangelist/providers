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
    markdown_negotiation: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 117
  human_in_the_loop: 0
  name: Google Cloud Contact Center AI Agentic Access
  operation_count: 197
  slug: google-cloud-contact-center-ai-agentic-access
  summary_line: 197 operations · 117 acting
api_count: 2
apis:
- baseURL: https://contactcenteraiplatform.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Contact Center AI — 123 operation(s) for projects.
  name: Google Cloud Contact Center AI Projects API
  slug: google-cloud-contact-center-ai-projects-api
artifact_total: 29
collections:
- collection_type: postman
  name: Google Cloud Contact Center AI Analyses API
  slug: postman-google-cloud-contact-center-ai-analyses-api
- collection_type: postman
  name: Google Cloud Contact Center AI Analyses Conversations API
  slug: postman-google-cloud-contact-center-ai-conversations-api
- collection_type: postman
  name: Google Cloud Contact Center AI Analyses Insights API
  slug: postman-google-cloud-contact-center-ai-insights-api
- collection_type: open
  name: Google Cloud Contact Center AI Analyses API
  slug: open-google-cloud-contact-center-ai-analyses-api
- collection_type: open
  name: Google Cloud Contact Center AI Analyses Conversations API
  slug: open-google-cloud-contact-center-ai-conversations-api
- collection_type: open
  name: Google Cloud Contact Center AI Analyses Insights API
  slug: open-google-cloud-contact-center-ai-insights-api
- collection_type: open
  name: Google Cloud Contact Center AI API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/rules/google-cloud-contact-center-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-contact-center-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/rules/google-cloud-contact-center-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-contact-center-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/json-ld/google-cloud-contact-center-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-contact-center-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/vocabulary/google-cloud-contact-center-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-contact-center-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/data-model/google-cloud-contact-center-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-contact-center-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/errors/google-cloud-contact-center-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-contact-center-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/conformance/google-cloud-contact-center-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-contact-center-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/llms/google-cloud-contact-center-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-contact-center-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/well-known/google-cloud-contact-center-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-contact-center-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/well-known/google-cloud-contact-center-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-contact-center-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/hosts/google-cloud-contact-center-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-contact-center-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/packages/google-cloud-contact-center-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-contact-center-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/packages/google-cloud-contact-center-ai-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-contact-center-ai-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794446615924178
- group: commercial
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/plans/google-cloud-contact-center-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-contact-center-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/rate-limits/google-cloud-contact-center-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-contact-center-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/finops/google-cloud-contact-center-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-contact-center-ai-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/capabilities/google-cloud-contact-center-ai-capability-edges.yml
  title: Google Cloud Contact Center AI Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-contact-center-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-contact-center-ai/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/agentic-access/google-cloud-contact-center-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-contact-center-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/security/google-cloud-contact-center-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-contact-center-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/security/google-cloud-contact-center-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-contact-center-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/authentication/google-cloud-contact-center-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-contact-center-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/scopes/google-cloud-contact-center-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-contact-center-ai-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/contact-center/ai
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/contact-center/ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/contact-center/ai/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/contact-center/ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/contact-center/ai/support
- group: design
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/json-ld/context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/terms/google-cloud-contact-center-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-contact-center-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/eligibility/google-cloud-contact-center-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-contact-center-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-contact-center-ai/data-license/google-cloud-contact-center-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-contact-center-ai-data-license.yml
created: '2026-03-13'
description: Google Cloud Contact Center AI (CCAI) provides AI-powered solutions for contact centers, enabling virtual agents, agent assist capabilities, and insights from customer conversations. It combines Dialogflow, speech-to-text, text-to-speech, and natural language processing to improve customer service.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Contact Center AI Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-contact-center-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-contact-center-ai.png
json_schemas:
- name: Conversation
  property_count: 11
  slug: conversation
- name: Analysis
  property_count: 3
  slug: google-cloud-contact-center-ai-analysis
- name: GoogleCloudContactcenterinsightsV1AnalysisRule
  property_count: 10
  slug: google-cloud-contact-center-ai-google-cloud-contactcenterinsights-v1-analysis-rule
- name: GoogleCloudContactcenterinsightsV1Conversation
  property_count: 25
  slug: google-cloud-contact-center-ai-google-cloud-contactcenterinsights-v1-conversation
- name: GoogleCloudContactcenterinsightsV1GenerativeInsightsRequest
  property_count: 10
  slug: google-cloud-contact-center-ai-google-cloud-contactcenterinsights-v1-generative-insights-request
- name: GoogleCloudContactcenterinsightsV1QaQuestion
  property_count: 16
  slug: google-cloud-contact-center-ai-google-cloud-contactcenterinsights-v1-qa-question
- name: GoogleCloudContactcenterinsightsV1Settings
  property_count: 14
  slug: google-cloud-contact-center-ai-google-cloud-contactcenterinsights-v1-settings
- name: GoogleIamV1Policy
  property_count: 4
  slug: google-cloud-contact-center-ai-google-iam-v1-policy
- name: Operation
  property_count: 4
  slug: google-cloud-contact-center-ai-operation
jsonld:
- class_count: 2
  name: context Context
  property_count: 0
  slug: context
- class_count: 120
  name: Google Cloud Contact Center Ai Context
  property_count: 346
  slug: google-cloud-contact-center-ai-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Contact Center AI
nav: Providers
network: true
overview: 'Google Cloud Contact Center AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Artificial Intelligence, Contact Center, Conversations, Customer Service, and Google Cloud.


  The Google Cloud Contact Center AI catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Contact Center AI''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, pricing, support, and 35 more developer resources.'
plans:
- name: Google Cloud Contact Center AI Plans Pricing
  plan_count: 3
  slug: google-cloud-contact-center-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Google Cloud Contact Center AI Rate Limits
  slug: google-cloud-contact-center-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Contact Center AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-contact-center-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Contact Center AI API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: google-cloud-contact-center-ai-rules
scopes:
- name: Google Cloud Contact Center AI Scopes
  scope_count: 1
  slug: google-cloud-contact-center-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.63
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 39.1
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-contact-center-ai/google-cloud-contact-center-ai-2026-06-20T182101.png
security:
- kind: authentication
  name: Google Cloud Contact Center AI Authentication
  slug: google-cloud-contact-center-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Contact Center AI Domain Security
  slug: google-cloud-contact-center-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Contact Center AI Vulnerability Disclosure
  slug: google-cloud-contact-center-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-contact-center-ai
tags:
- Artificial Intelligence
- Contact Center
- Conversations
- Customer Service
- Google Cloud
- Virtual Agents
website: https://www.google.com/
---
