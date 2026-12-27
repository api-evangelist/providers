---
access_model:
  confidence: high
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
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Google Cloud Data Fusion Agentic Access
  operation_count: 19
  slug: google-cloud-data-fusion-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://datafusion.googleapis.com
  baseurl_source: declared
  description: The Cloud Data Fusion Projects API from Google Cloud Data Fusion — 14 operation(s) for cloud data fusion projects.
  name: Google Cloud Data Fusion Cloud Data Fusion Projects API
  phrasing_intents:
  - id: datafusion.projects.locations.list
    intent: List locations where Data Fusion runs
    question: Which regions and zones support Cloud Data Fusion?
  - id: datafusion.projects.locations.get
    intent: Get a Data Fusion location
    question: What details are available for one Data Fusion location?
  - id: datafusion.projects.locations.operations.list
    intent: List long-running operations
    question: What long-running operations are in progress for my instance?
  - id: datafusion.projects.locations.operations.cancel
    intent: Cancel a long-running operation
    question: Can I stop a long-running operation that is still running?
  - id: datafusion.projects.locations.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished yet?
  - id: datafusion.projects.locations.operations.delete
    intent: Delete a long-running operation
    question: Can I delete an operation record I no longer care about?
  - id: datafusion.projects.locations.instances.setIamPolicy
    intent: Set the IAM policy on a Data Fusion instance
    question: How do I change who has access to my Data Fusion instance?
  - id: datafusion.projects.locations.instances.delete
    intent: Delete a Data Fusion instance
    question: How do I delete a Data Fusion instance?
  phrasing_ops: 19
  slug: google-cloud-data-fusion-projects-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Cloud Data Fusion Instances API
  slug: postman-google-cloud-data-fusion-instances-api
- collection_type: postman
  name: Google Cloud Data Fusion Instances Locations API
  slug: postman-google-cloud-data-fusion-locations-api
- collection_type: postman
  name: Google Cloud Data Fusion Instances Operations API
  slug: postman-google-cloud-data-fusion-operations-api
- collection_type: open
  name: Google Cloud Data Fusion Instances API
  slug: open-google-cloud-data-fusion-instances-api
- collection_type: open
  name: Google Cloud Data Fusion Instances Locations API
  slug: open-google-cloud-data-fusion-locations-api
- collection_type: open
  name: Google Cloud Data Fusion Instances Operations API
  slug: open-google-cloud-data-fusion-operations-api
- collection_type: open
  name: Google Cloud Data Fusion API
  slug: open-google-cloud-data-fusion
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794446619114249
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/rules/google-cloud-data-fusion-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-data-fusion-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/rules/google-cloud-data-fusion-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-data-fusion-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/vocabulary/google-cloud-data-fusion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-data-fusion-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/data-model/google-cloud-data-fusion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-data-fusion-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-data-fusion/changelog/google-cloud-data-fusion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-data-fusion-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/conventions/google-cloud-data-fusion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-data-fusion-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/data-fusion/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/lifecycle/google-cloud-data-fusion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-data-fusion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/errors/google-cloud-data-fusion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-data-fusion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/conformance/google-cloud-data-fusion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-data-fusion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-data-fusion/llms/google-cloud-data-fusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-data-fusion-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-data-fusion/well-known/google-cloud-data-fusion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-data-fusion-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-data-fusion/hosts/google-cloud-data-fusion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-data-fusion-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-data-fusion/packages/google-cloud-data-fusion-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-data-fusion-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-data-fusion/packages/google-cloud-data-fusion-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-data-fusion-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-fusion/plans/google-cloud-data-fusion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-data-fusion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-data-fusion/rate-limits/google-cloud-data-fusion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-data-fusion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-fusion/finops/google-cloud-data-fusion-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-data-fusion-finops.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/data-fusion
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-data-fusion/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-data-fusion/agentic-access/google-cloud-data-fusion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-data-fusion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-fusion/security/google-cloud-data-fusion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-data-fusion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-fusion/security/google-cloud-data-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-data-fusion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-fusion/authentication/google-cloud-data-fusion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-data-fusion-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-fusion/scopes/google-cloud-data-fusion-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-data-fusion-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/data-fusion
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/data-fusion/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/data-fusion/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/data-fusion/docs/access-control
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/data-fusion/pricing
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
  type: ChangeLog
  url: https://cloud.google.com/data-fusion/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/data-fusion/docs/reference/rest
- group: operate
  title: ''
  type: SLA
  url: https://cloud.google.com/data-fusion/sla
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/data-fusion/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-data-fusion/json-ld/google-cloud-data-fusion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-data-fusion-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-fusion/terms/google-cloud-data-fusion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-data-fusion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-data-fusion/eligibility/google-cloud-data-fusion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-data-fusion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-fusion/data-license/google-cloud-data-fusion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-data-fusion-data-license.yml
created: '2026-03-13'
description: Google Cloud Data Fusion is a fully managed, cloud-native data integration service that helps users build and manage ETL/ELT data pipelines. It provides a visual point-and-click interface for building data transformation pipelines, powered by the open-source CDAP framework. It is managed through the Cloud Data Fusion REST API (datafusion.googleapis.com) for instances, locations, operations and versions.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Data Fusion Finops
  primary_unit: hour
  service_category: ''
  slug: google-cloud-data-fusion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-data-fusion.png
json_schemas:
- name: DnsPeering
  property_count: 5
  slug: google-cloud-data-fusion-dns-peering
- name: Google Cloud Data Fusion Instance
  property_count: 17
  slug: google-cloud-data-fusion-instance
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-data-fusion-list-operations-response
- name: Location
  property_count: 5
  slug: google-cloud-data-fusion-location
- name: Operation
  property_count: 5
  slug: google-cloud-data-fusion-operation
- name: Policy
  property_count: 4
  slug: google-cloud-data-fusion-policy
jsonld:
- class_count: 14
  name: Google Cloud Data Fusion Context
  property_count: 1
  slug: google-cloud-data-fusion-context
layout: provider
modified: '2026-11-11'
name: Google Cloud Data Fusion
nav: Providers
network: true
overview: 'Google Cloud Data Fusion is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Data Fusion Projects API. Tagged areas include Data Integration, Data Pipeline, ETL, Google Cloud, and ELT.


  The Google Cloud Data Fusion catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Data Fusion''s developer surface includes sandbox, changelog, authentication, developer portal, getting-started guide, documentation, pricing, and 39 more developer resources.'
plans:
- name: Google Cloud Data Fusion Plans Pricing
  plan_count: 4
  slug: google-cloud-data-fusion-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Google Cloud Data Fusion Rate Limits
  slug: google-cloud-data-fusion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Data Fusion — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-data-fusion-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Data Fusion API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: google-cloud-data-fusion-rules
scopes:
- name: Google Cloud Data Fusion Scopes
  scope_count: 1
  slug: google-cloud-data-fusion-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 71.4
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
    base: 68.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.37
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 68.6
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 71.4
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
screenshot: https://apis.io/screenshots/google-cloud-data-fusion/google-cloud-data-fusion-2026-06-20T182058.png
security:
- kind: authentication
  name: Google Cloud Data Fusion Authentication
  slug: google-cloud-data-fusion-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Data Fusion Domain Security
  slug: google-cloud-data-fusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Data Fusion Vulnerability Disclosure
  slug: google-cloud-data-fusion-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-data-fusion
tags:
- Data Integration
- Data Pipeline
- ETL
- Google Cloud
- ELT
- CDAP
website: https://cloud.google.com/data-fusion
---
