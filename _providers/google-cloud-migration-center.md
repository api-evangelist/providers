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
  - finops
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: Google Cloud Migration Center Agentic Access
  operation_count: 119
  slug: google-cloud-migration-center-agentic-access
  summary_line: 119 operations · 68 acting
api_count: 2
apis:
- baseURL: https://migrationcenter.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Migration Center — 75 operation(s) for projects.
  name: Google Cloud Migration Center Projects API
  slug: google-cloud-migration-center-projects-api
artifact_total: 33
collections:
- collection_type: postman
  name: Google Cloud Migration Center Google Migration Center Assets API
  slug: postman-google-cloud-migration-center-assets-api
- collection_type: postman
  name: Google Cloud Migration Center Google Migration Center Assets Groups API
  slug: postman-google-cloud-migration-center-groups-api
- collection_type: postman
  name: Google Cloud Migration Center Google Migration Center Assets ImportJobs API
  slug: postman-google-cloud-migration-center-importjobs-api
- collection_type: postman
  name: Google Cloud Migration Center Google Migration Center Assets PreferenceSets API
  slug: postman-google-cloud-migration-center-preferencesets-api
- collection_type: open
  name: Google Cloud Migration Center Google Migration Center Assets API
  slug: open-google-cloud-migration-center-assets-api
- collection_type: open
  name: Google Cloud Migration Center Google Migration Center Assets Groups API
  slug: open-google-cloud-migration-center-groups-api
- collection_type: open
  name: Google Cloud Migration Center Google Migration Center Assets ImportJobs API
  slug: open-google-cloud-migration-center-importjobs-api
- collection_type: open
  name: Google Cloud Migration Center Google Migration Center Assets PreferenceSets API
  slug: open-google-cloud-migration-center-preferencesets-api
- collection_type: open
  name: Google Cloud Migration Center Google Migration Center API
  slug: open-migration-center-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/rules/google-cloud-migration-center-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-migration-center-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/rules/google-cloud-migration-center-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-migration-center-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/vocabulary/google-cloud-migration-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-migration-center-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/data-model/google-cloud-migration-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-migration-center-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-migration-center/changelog/google-cloud-migration-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-migration-center-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/conventions/google-cloud-migration-center-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-migration-center-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/conventions/google-cloud-migration-center-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-migration-center-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/migration-center/docs/deprecations
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/lifecycle/google-cloud-migration-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-migration-center-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/errors/google-cloud-migration-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-migration-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/conformance/google-cloud-migration-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-migration-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-migration-center/llms/google-cloud-migration-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-migration-center-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-migration-center/well-known/google-cloud-migration-center-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-migration-center-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-migration-center/well-known/google-cloud-migration-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-migration-center-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-migration-center/hosts/google-cloud-migration-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-migration-center-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-migration-center/packages/google-cloud-migration-center-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-migration-center-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-migration-center/packages/google-cloud-migration-center-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-migration-center-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-936399807:1794450187984946
- group: operate
  href: https://artifacts.apis.io/google-cloud-migration-center/rate-limits/google-cloud-migration-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-migration-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-migration-center/finops/google-cloud-migration-center-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-migration-center-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-migration-center/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-migration-center/agentic-access/google-cloud-migration-center-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-migration-center-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-migration-center/security/google-cloud-migration-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-migration-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-migration-center/security/google-cloud-migration-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-migration-center-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-migration-center/authentication/google-cloud-migration-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-migration-center-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-migration-center/scopes/google-cloud-migration-center-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-migration-center-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/migration-center
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/migration-center/docs/get-started-with-migration-center
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/migration-center/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/migration-center/docs/release-notes
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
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
- group: design
  href: https://artifacts.apis.io/google-cloud-migration-center/json-ld/google-cloud-migration-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-migration-center-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-migration-center/terms/google-cloud-migration-center-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-migration-center-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-migration-center/eligibility/google-cloud-migration-center-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-migration-center-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-migration-center/ai-preferences/google-cloud-migration-center-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-migration-center-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-migration-center/data-license/google-cloud-migration-center-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-migration-center-data-license.yml
created: '2026-03-13'
description: Google Cloud Migration Center is a unified platform that helps accelerate end-to-end cloud migration journeys from on-premises or other cloud environments to Google Cloud. It provides discovery, assessment, and planning tools to help organizations understand their existing infrastructure and plan optimal migration strategies.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Migration Center Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-migration-center-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-migration-center.png
json_schemas:
- name: Google Cloud Migration Center Asset
  property_count: 8
  slug: google-cloud-migration-center-asset
- name: AssetsExportJob
  property_count: 11
  slug: google-cloud-migration-center-assets-export-job
- name: CloneJob
  property_count: 9
  slug: google-cloud-migration-center-clone-job
- name: CutoverJob
  property_count: 11
  slug: google-cloud-migration-center-cutover-job
- name: DatacenterConnector
  property_count: 14
  slug: google-cloud-migration-center-datacenter-connector
- name: DiscoveryClient
  property_count: 15
  slug: google-cloud-migration-center-discovery-client
- name: ImageImportJob
  property_count: 11
  slug: google-cloud-migration-center-image-import-job
- name: ImportJob
  property_count: 10
  slug: google-cloud-migration-center-import-job
- name: MigratingVm
  property_count: 24
  slug: google-cloud-migration-center-migrating-vm
- name: Operation
  property_count: 5
  slug: google-cloud-migration-center-operation
- name: Source
  property_count: 11
  slug: google-cloud-migration-center-source
- name: UtilizationReport
  property_count: 10
  slug: google-cloud-migration-center-utilization-report
jsonld:
- class_count: 0
  name: Google Cloud Migration Center Context
  property_count: 4
  slug: google-cloud-migration-center-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Migration Center
nav: Providers
network: true
overview: 'Google Cloud Migration Center publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Cloud Migration, Discovery, Infrastructure, Migration, and Planning.


  The Google Cloud Migration Center catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Migration Center''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 38 more developer resources.'
plans:
- name: Google Cloud Migration Center Plans Pricing
  plan_count: 0
  slug: google-cloud-migration-center-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Google Cloud Migration Center Rate Limits
  slug: google-cloud-migration-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Migration Center — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-migration-center-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Migration Center API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: google-cloud-migration-center-rules
scopes:
- name: Google Cloud Migration Center Scopes
  scope_count: 1
  slug: google-cloud-migration-center-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 61.6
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
    base: 58.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.58
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 60.0
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 61.6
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
screenshot: https://apis.io/screenshots/google-cloud-migration-center/google-cloud-migration-center-2026-06-20T182120.png
security:
- kind: authentication
  name: Google Cloud Migration Center Authentication
  slug: google-cloud-migration-center-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Migration Center Domain Security
  slug: google-cloud-migration-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Migration Center Vulnerability Disclosure
  slug: google-cloud-migration-center-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-migration-center
tags:
- Cloud Migration
- Discovery
- Infrastructure
- Migration
- Planning
website: https://www.google.com/
---
