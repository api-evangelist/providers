---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Google Cloud CDN Agentic Access
  operation_count: 7
  slug: google-cloud-cdn-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: Manage CDN-enabled backend services
  name: Google Cloud CDN BackendServices API
  phrasing_intents:
  - id: listBackendServices
    intent: List global backend services
    question: Which backend services with CDN enabled exist in my project?
  - id: insertBackendService
    intent: Create a backend service with CDN
    question: How do I create a backend service that Cloud CDN can cache?
  - id: getBackendService
    intent: Get a global backend service
    question: What protocol and backends does a given backend service use?
  - id: patchBackendService
    intent: Update a backend service
    question: Can I change the CDN policy on an existing backend service?
  - id: deleteBackendService
    intent: Delete a backend service
    question: How do I remove a backend service I no longer use?
  phrasing_ops: 5
  slug: google-cloud-cdn-backendservices-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: Invalidate cached content
  name: Google Cloud CDN Cache Invalidation API
  phrasing_intents:
  - id: invalidateCache
    intent: Invalidate cached content for a URL map
    question: How do I purge cached content for a Cloud CDN URL map?
  - id: invalidateCache
    intent: Invalidate cached content for a backend service
    question: How do I clear the CDN cache for a backend service?
  phrasing_ops: 2
  slug: google-cloud-cdn-cache-invalidation-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage URL maps for routing
  name: Google Cloud CDN URL maps API
  phrasing_intents:
  - id: listUrlMaps
    intent: List URL maps for Cloud CDN
    question: Which URL maps are configured for Cloud CDN in my project?
  phrasing_ops: 1
  slug: google-cloud-cdn-url-maps-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Cloud CDN BackendServices API
  slug: postman-google-cloud-cdn-backendservices-api
- collection_type: postman
  name: Google Cloud CDN BackendServices CacheInvalidation API
  slug: postman-google-cloud-cdn-cacheinvalidation-api
- collection_type: postman
  name: Google Cloud CDN BackendServices UrlMaps API
  slug: postman-google-cloud-cdn-urlmaps-api
- collection_type: open
  name: Google Cloud CDN API
  slug: open-cdn
- collection_type: open
  name: Google Cloud CDN BackendServices API
  slug: open-google-cloud-cdn-backendservices-api
- collection_type: open
  name: Google Cloud CDN BackendServices CacheInvalidation API
  slug: open-google-cloud-cdn-cacheinvalidation-api
- collection_type: open
  name: Google Cloud CDN BackendServices UrlMaps API
  slug: open-google-cloud-cdn-urlmaps-api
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S524009570:1794446612517185
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/rules/google-cloud-cdn-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-cdn-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/rules/google-cloud-cdn-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-cdn-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/json-ld/google-cloud-cdn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-cdn-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/vocabulary/google-cloud-cdn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-cdn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/data-model/google-cloud-cdn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-cdn-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-cdn/cli/google-cloud-cdn-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-cdn-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-cdn/changelog/google-cloud-cdn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-cdn-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/conventions/google-cloud-cdn-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-cdn-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/conventions/google-cloud-cdn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-cdn-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/lifecycle/google-cloud-cdn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-cdn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/conformance/google-cloud-cdn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-cdn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-cdn/llms/google-cloud-cdn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-cdn-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-cdn/mcp/google-cloud-cdn-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-cdn-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-cdn/mcp/google-cloud-cdn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-cdn-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-cdn/well-known/google-cloud-cdn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-cdn-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-cdn/well-known/google-cloud-cdn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-cdn-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-cdn/hosts/google-cloud-cdn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-cdn-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-cdn/packages/google-cloud-cdn-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-cdn-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-cdn/packages/google-cloud-cdn-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-cdn-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-cdn/finops/google-cloud-cdn-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-cdn-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-cdn/vendor-facets/google-cloud-cdn-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/google-cloud-cdn-vendor-facets.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-cdn/rate-limits/google-cloud-cdn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-cdn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-cdn/plans/google-cloud-cdn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-cdn-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-cdn/capabilities/google-cloud-cdn-capability-edges.yml
  title: Google Cloud CDN Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-cdn-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-cdn/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-cdn/agentic-access/google-cloud-cdn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-cdn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-cdn/security/google-cloud-cdn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-cdn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-cdn/security/google-cloud-cdn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-cdn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-cdn/authentication/google-cloud-cdn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-cdn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-cdn/scopes/google-cloud-cdn-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-cdn-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/cdn
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/cdn/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/cdn/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/cdn/pricing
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
  url: https://cloud.google.com/support
- group: design
  href: https://artifacts.apis.io/google-cloud-cdn/json-ld/cdn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cdn-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-cdn/terms/google-cloud-cdn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-cdn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-cdn/eligibility/google-cloud-cdn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-cdn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-cdn/data-license/google-cloud-cdn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-cdn-data-license.yml
created: '2026-03-13'
description: Google Cloud CDN (Content Delivery Network) uses Google's globally distributed edge points of presence to cache HTTP(S) load-balanced content close to users. It accelerates content delivery, reduces serving costs, and improves availability by leveraging Google's global network infrastructure for fast, reliable content distribution.
finops:
- has_sources: true
  method: derived
  name: Google Cloud CDN Finops
  primary_unit: gib
  service_category: ''
  slug: google-cloud-cdn-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-cdn.png
json_schemas:
- name: Google Cloud CDN Backend Service
  property_count: 10
  slug: cdn-backendservice
jsonld:
- class_count: 10
  name: Cdn Context
  property_count: 3
  slug: cdn-context
- class_count: 4
  name: Google Cloud Cdn Context
  property_count: 20
  slug: google-cloud-cdn-context
layout: provider
mcp_servers:
- description: Remote MCP server at compute.googleapis.com requiring OAuth; 29 tools listed.
  name: Compute Engine API MCP server (covers the API host Cloud CDN uses)
  slug: compute-engine-api-mcp-server-covers-the-api-host-cloud-cdn-uses
modified: '2026-05-19'
name: Google Cloud CDN
nav: Providers
network: true
overview: 'Google Cloud CDN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: BackendServices API, Cache Invalidation API, and URL maps API. Tagged areas include Caching, CDN, Content Delivery, Google Cloud, and Networking.


  The Google Cloud CDN catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud CDN''s developer surface includes sandbox, CLI, changelog, authentication, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud CDN Plans Pricing
  plan_count: 9
  slug: google-cloud-cdn-plans-pricing
- name: Google Cloud CDN Price Estimates
  plan_count: 0
  slug: google-cloud-cdn-price-estimates
random_paper: 11
rate_limits:
- limit_count: 3
  name: Google Cloud CDN Rate Limits
  slug: google-cloud-cdn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud CDN — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-cdn-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud CDN API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-cdn-rules
scopes:
- name: Google Cloud CDN Scopes
  scope_count: 2
  slug: google-cloud-cdn-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.2
  coverage:
    artifact_dirs: 41
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 77.9
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-cdn/google-cloud-cdn-2026-06-20T182051.png
security:
- kind: authentication
  name: Google Cloud CDN Authentication
  slug: google-cloud-cdn-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud CDN Domain Security
  slug: google-cloud-cdn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud CDN Vulnerability Disclosure
  slug: google-cloud-cdn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-cdn
tags:
- Caching
- CDN
- Content Delivery
- Google Cloud
- Networking
website: https://www.google.com/
---
