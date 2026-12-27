---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 155
  human_in_the_loop: 11
  name: Vertex AI Search Agentic Access
  operation_count: 278
  slug: vertex-ai-search-agentic-access
  summary_line: 278 operations · 155 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://discoveryengine.googleapis.com
  baseurl_source: declared
  description: 'Google Cloud Discovery Engine API v1 project resources behind Vertex AI Search (Agent Search): data stores, engines, serving configs, search, answer, documents, user events and operations. Generated f'
  name: Discovery Engine API (Vertex AI Search) - Projects
  slug: vertex-ai-search-projects-api
- description: Google-hosted remote MCP server for Agent Search exposing search, conversational_search and list_engines tools over the Discovery Engine API.
  name: Vertex AI Search (Agent Search) MCP Server
  slug: vertex-ai-search-mcp
- baseURL: https://discoveryengine.googleapis.com
  baseurl_source: declared
  description: The BillingAccounts API from Vertex AI Search — 2 operation(s) for billingaccounts.
  name: Vertex AI Search Billing Accounts API
  slug: vertex-ai-search-billingaccounts-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/vertex-ai-search/llms/vertex-ai-search-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertex-ai-search-llms.txt
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/conventions/vertex-ai-search-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vertex-ai-search-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: agent
  href: https://artifacts.apis.io/vertex-ai-search/agentic-access/vertex-ai-search-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertex-ai-search-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vertex-ai-search/rate-limits/vertex-ai-search-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vertex-ai-search-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vertex-ai-search/plans/vertex-ai-search-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vertex-ai-search-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/lifecycle/vertex-ai-search-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vertex-ai-search-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/errors/vertex-ai-search-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vertex-ai-search-problem-types.yml
- group: build
  href: https://artifacts.apis.io/vertex-ai-search/integrations/vertex-ai-search-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vertex-ai-search-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/vertex-ai-search/packages/vertex-ai-search-packages.yml
  title: ''
  type: SDKs
  url: packages/vertex-ai-search-packages.yml
- group: build
  href: https://artifacts.apis.io/vertex-ai-search/packages/vertex-ai-search-packages.yml
  title: ''
  type: Packages
  url: packages/vertex-ai-search-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: auth
  href: https://artifacts.apis.io/vertex-ai-search/scopes/vertex-ai-search-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vertex-ai-search-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vertex-ai-search/authentication/vertex-ai-search-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertex-ai-search-authentication.yml
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/rules/vertex-ai-search-rules.yml
  title: ''
  type: Spectral
  url: rules/vertex-ai-search-rules.yml
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/json-ld/vertex-ai-search-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertex-ai-search-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/vocabulary/vertex-ai-search-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertex-ai-search-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/data-model/vertex-ai-search-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertex-ai-search-data-model.yml
- group: design
  href: https://artifacts.apis.io/vertex-ai-search/conformance/vertex-ai-search-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertex-ai-search-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vertex-ai-search/well-known/vertex-ai-search-google-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertex-ai-search-google-security.txt
- group: agent
  href: https://artifacts.apis.io/vertex-ai-search/well-known/vertex-ai-search-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertex-ai-search-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertex-ai-search/hosts/vertex-ai-search-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertex-ai-search-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S456074708:1791925249456281
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/docs/get-started/
- group: auth
  href: https://artifacts.apis.io/vertex-ai-search/security/vertex-ai-search-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vertex-ai-search-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vertex-ai-search/security/vertex-ai-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertex-ai-search-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/products/gemini-enterprise-agent-platform/agent-search
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-search-and-conversation-is-now-generally-available
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/generative-ai-app-builder/docs/libraries
- group: commercial
  href: https://artifacts.apis.io/vertex-ai-search/terms/vertex-ai-search-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vertex-ai-search-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vertex-ai-search/privacy/vertex-ai-search-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vertex-ai-search-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vertex-ai-search/eligibility/vertex-ai-search-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vertex-ai-search-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vertex-ai-search/ai-preferences/vertex-ai-search-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vertex-ai-search-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vertex-ai-search/data-license/vertex-ai-search-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vertex-ai-search-data-license.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/generative-ai-app-builder/docs/reference/rest
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/generative-ai-app-builder/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
created: '2026-10-13'
description: Vertex AI Search is Google Cloud’s enterprise search solution that leverages generative AI to enable organizations to index, search, and retrieve information across structured and unstructured data sources. It integrates with Vertex AI, BigQuery, and other Google Cloud services to provide semantic search, relevance tuning, and secure access controls, helping businesses unlock insights from their data at scale.
image: https://cloud.google.com/_static/cloud/images/social-icon-google-cloud-1200-630.png
json_schemas:
- name: GetComputemetadataV1InstanceServiceAccountsDefaultDefaultidR
  property_count: 3
  slug: vertex-ai-search-get-computemetadata-v1-instance-service-accounts-default-defaultid-r
- name: GetTokeninfoResponse
  property_count: 8
  slug: vertex-ai-search-get-tokeninfo-response
- name: GoogleCloudDiscoveryengineV1DataConnector
  property_count: 48
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-data-connector
- name: GoogleCloudDiscoveryengineV1DataStore
  property_count: 24
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-data-store
- name: GoogleCloudDiscoveryengineV1DistributeLicenseConfigRequest
  property_count: 4
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-distribute-license-config-request
- name: GoogleCloudDiscoveryengineV1DistributeLicenseConfigResponse
  property_count: 1
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-distribute-license-config-response
- name: GoogleCloudDiscoveryengineV1Engine
  property_count: 30
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-engine
- name: GoogleCloudDiscoveryengineV1RetractLicenseConfigRequest
  property_count: 3
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-retract-license-config-request
- name: GoogleCloudDiscoveryengineV1RetractLicenseConfigResponse
  property_count: 1
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-retract-license-config-response
- name: GoogleCloudDiscoveryengineV1SearchRequest
  property_count: 38
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-search-request
- name: GoogleCloudDiscoveryengineV1UserEvent
  property_count: 24
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-user-event
- name: GoogleCloudDiscoveryengineV1WidgetConfig
  property_count: 38
  slug: vertex-ai-search-google-cloud-discoveryengine-v1-widget-config
- name: PostRequest
  property_count: 4
  slug: vertex-ai-search-post-request
- name: PostV1BetaModelsGemini35FlashGeneratecontentRequest
  property_count: 1
  slug: vertex-ai-search-post-v1-beta-models-gemini35-flash-generatecontent-request
- name: PostV1ProjectsServiceaccountsRequest
  property_count: 2
  slug: vertex-ai-search-post-v1-projects-serviceaccounts-request
- name: PostV2ProjectsRequest
  property_count: 2
  slug: vertex-ai-search-post-v2-projects-request
jsonld:
- class_count: 6
  name: Vertex Ai Search Context
  property_count: 19
  slug: vertex-ai-search-context
layout: provider
mcp_servers:
- description: Remote MCP server at discoveryengine.googleapis.com requiring OAuth; 3 tools listed.
  name: Vertex AI Search (Agent Search) MCP server
  slug: vertex-ai-search-agent-search-mcp-server
modified: '2026-11-12'
name: Vertex AI Search
nav: Providers
network: true
overview: 'Vertex AI Search publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Discovery Engine API (Vertex AI Search) - Projects, Billing Accounts API, and 1 more. Tagged areas include Company, Artificial Intelligence, Search, Enterprise, and Google Cloud.


  The Vertex AI Search catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vertex AI Search''s developer surface includes sandbox, authentication, getting-started guide, engineering blog, documentation, API reference, pricing, and 37 more developer resources.'
plans:
- name: Vertex AI Search Plans Pricing
  plan_count: 4
  slug: vertex-ai-search-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 12
  name: Vertex AI Search Rate Limits
  slug: vertex-ai-search-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Vertex AI Search API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: vertex-ai-search-rules
scopes:
- name: Vertex AI Search Scopes
  scope_count: 5
  slug: vertex-ai-search-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.3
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
    base: 69.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.25
  coverage:
    artifact_dirs: 34
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 78.6
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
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
screenshot: https://apis.io/screenshots/vertex-ai-search/vertex-ai-search-2026-11-03T145735.png
security:
- kind: authentication
  name: Vertex AI Search Authentication
  slug: vertex-ai-search-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Vertex AI Search Domain Security
  slug: vertex-ai-search-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vertex AI Search Vulnerability Disclosure
  slug: vertex-ai-search-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vertex-ai-search
tags:
- Company
- Artificial Intelligence
- Search
- Enterprise
- Google Cloud
website: https://cloud.google.com/products/gemini-enterprise-agent-platform/agent-search
---
