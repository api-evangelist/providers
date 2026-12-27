---
access_model:
  confidence: medium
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 2
  name: Google Cloud Firestore Agentic Access
  operation_count: 60
  slug: google-cloud-firestore-agentic-access
  summary_line: 60 operations · 38 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://firestore.googleapis.com
  baseurl_source: declared
  description: The Cloud Firestore Projects API from Google Cloud Firestore — 42 operation(s) for cloud firestore projects.
  name: Google Cloud Firestore Cloud Firestore Projects API
  phrasing_intents:
  - id: firestore.projects.locations.list
    intent: List Firestore locations
    question: Which regions and locations can I create Firestore databases in?
  - id: firestore.projects.locations.get
    intent: Get a Firestore location
    question: What details are available for one Firestore location?
  - id: firestore.projects.locations.backups.list
    intent: List backups in a location
    question: Which backups exist for my Firestore databases in a region?
  - id: firestore.projects.locations.backups.delete
    intent: Delete a backup
    question: How do I delete an old Firestore backup?
  - id: firestore.projects.locations.backups.get
    intent: Get a backup
    question: What are the details of one Firestore backup?
  - id: firestore.projects.databases.get
    intent: Get a Firestore database
    question: What are the details of one Firestore database?
  - id: firestore.projects.databases.delete
    intent: Delete a Firestore database
    question: How do I delete a Firestore database?
  - id: firestore.projects.databases.patch
    intent: Update a Firestore database
    question: How do I change the delete protection on a Firestore database?
  phrasing_ops: 60
  slug: google-cloud-firestore-projects-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Firestore Databases API
  slug: postman-google-cloud-firestore-databases-api
- collection_type: postman
  name: Google Cloud Firestore Databases Documents API
  slug: postman-google-cloud-firestore-documents-api
- collection_type: open
  name: Google Cloud Firestore API
  slug: open-cloud-firestore
- collection_type: open
  name: Google Cloud Firestore Databases API
  slug: open-google-cloud-firestore-databases-api
- collection_type: open
  name: Google Cloud Firestore Databases Documents API
  slug: open-google-cloud-firestore-documents-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/rules/google-cloud-firestore-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-firestore-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/rules/google-cloud-firestore-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-firestore-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/vocabulary/google-cloud-firestore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-firestore-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/data-model/google-cloud-firestore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-firestore-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-firestore/changelog/google-cloud-firestore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-firestore-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/conventions/google-cloud-firestore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-firestore-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/errors/google-cloud-firestore-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-firestore-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/errors/google-cloud-firestore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-firestore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/conformance/google-cloud-firestore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-firestore-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-firestore/llms/google-cloud-firestore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-firestore-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-firestore/mcp/google-cloud-firestore-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-firestore-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-firestore/mcp/google-cloud-firestore-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-firestore-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-firestore/well-known/google-cloud-firestore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-firestore-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-firestore/well-known/google-cloud-firestore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-firestore-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-firestore/hosts/google-cloud-firestore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-firestore-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-firestore/integrations/google-cloud-firestore-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-firestore-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-firestore/packages/google-cloud-firestore-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-firestore-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-firestore/packages/google-cloud-firestore-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-firestore-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794450182870556
- group: commercial
  href: https://artifacts.apis.io/google-cloud-firestore/plans/google-cloud-firestore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-firestore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-firestore/rate-limits/google-cloud-firestore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-firestore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-firestore/finops/google-cloud-firestore-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-firestore-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-firestore/capabilities/google-cloud-firestore-capability-edges.yml
  title: Google Cloud Firestore Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-firestore-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-firestore/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-firestore/agentic-access/google-cloud-firestore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-firestore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-firestore/security/google-cloud-firestore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-firestore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-firestore/security/google-cloud-firestore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-firestore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-firestore/authentication/google-cloud-firestore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-firestore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-firestore/scopes/google-cloud-firestore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-firestore-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/firestore
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/firestore/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/firestore/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/firestore/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/firestore/pricing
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
  url: https://cloud.google.com/firestore/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-firestore/json-ld/google-cloud-firestore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-firestore-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-firestore/terms/google-cloud-firestore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-firestore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-firestore/eligibility/google-cloud-firestore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-firestore-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-firestore/data-license/google-cloud-firestore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-firestore-data-license.yml
created: '2026-03-13'
description: Google Cloud Firestore is a flexible, scalable NoSQL cloud database for mobile, web, and server development. It keeps data in sync across client apps through real-time listeners and offers offline support for mobile and web, enabling responsive apps that work regardless of network latency or internet connectivity. Firestore supports ACID transactions, automatic multi-region data replication, and strong consistency guarantees.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Firestore Finops
  primary_unit: gib
  service_category: ''
  slug: google-cloud-firestore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-firestore.png
json_schemas:
- name: Google Cloud Firestore Document
  property_count: 4
  slug: document
- name: Document
  property_count: 4
  slug: google-cloud-firestore-document
- name: ExecutePipelineResponse
  property_count: 4
  slug: google-cloud-firestore-execute-pipeline-response
- name: GoogleFirestoreAdminV1Database
  property_count: 24
  slug: google-cloud-firestore-google-firestore-admin-v1-database
- name: GoogleFirestoreAdminV1Field
  property_count: 3
  slug: google-cloud-firestore-google-firestore-admin-v1-field
- name: GoogleFirestoreAdminV1Index
  property_count: 10
  slug: google-cloud-firestore-google-firestore-admin-v1-index
- name: PartitionQueryRequest
  property_count: 6
  slug: google-cloud-firestore-partition-query-request
jsonld:
- class_count: 18
  name: Google Cloud Firestore Context
  property_count: 0
  slug: google-cloud-firestore-context
layout: provider
mcp_servers:
- description: Remote MCP server at firestore.googleapis.com requiring OAuth; 23 tools listed.
  name: Google Cloud Firestore MCP server
  slug: google-cloud-firestore-mcp-server
modified: '2026-05-19'
name: Google Cloud Firestore
nav: Providers
network: true
overview: 'Google Cloud Firestore is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Firestore Projects API. Tagged areas include Database, Documents, Google Cloud, NoSQL, and Real-Time.


  The Google Cloud Firestore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Firestore''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 40 more developer resources.'
plans:
- name: Google Cloud Firestore Plans Pricing
  plan_count: 13
  slug: google-cloud-firestore-plans-pricing
- name: Google Cloud Firestore Price Estimates
  plan_count: 0
  slug: google-cloud-firestore-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: Google Cloud Firestore Rate Limits
  slug: google-cloud-firestore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Firestore — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-firestore-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Firestore API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-firestore-rules
scopes:
- name: Google Cloud Firestore Scopes
  scope_count: 2
  slug: google-cloud-firestore-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.3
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
    base: 66.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.3
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 64.7
    discoverability: 85.0
    operational_transparency: 50.0
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-cloud-firestore/google-cloud-firestore-2026-06-20T182112.png
security:
- kind: authentication
  name: Google Cloud Firestore Authentication
  slug: google-cloud-firestore-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Firestore Domain Security
  slug: google-cloud-firestore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Firestore Vulnerability Disclosure
  slug: google-cloud-firestore-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-firestore
tags:
- Database
- Documents
- Google Cloud
- NoSQL
- Real-Time
website: https://www.google.com/
---
