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
    cli: three_quarters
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Google Earth Engine REST Agentic Access
  operation_count: 53
  slug: google-earth-engine-agentic-access
  summary_line: 53 operations · 37 acting
api_count: 1
apis:
- baseURL: https://earthengine.googleapis.com/v1
  baseurl_source: declared
  description: The Projects API from Google Earth Engine REST — 10 operation(s) for projects.
  name: Google Earth Engine REST Projects API
  phrasing_intents:
  - id: earthengine.projects.updateConfig
    intent: Update a project's config state
    question: How do I change the config state of a project?
  - id: earthengine.projects.getConfig
    intent: Get a project's config state
    question: What is the current config state of my Earth Engine project?
  - id: earthengine.projects.listAssets
    intent: List assets in a project
    question: Which folders and image collections are in my project?
  - id: earthengine.projects.videoMap.export
    intent: Export a tiled video map
    question: How do I export a tiled video map of an expression?
  - id: earthengine.projects.operations.delete
    intent: Delete an operation
    question: Can I delete an operation I no longer care about?
  - id: earthengine.projects.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished?
  - id: earthengine.projects.operations.list
    intent: List long-running operations
    question: What long-running operations are running in my project?
  - id: earthengine.projects.operations.wait
    intent: Wait for an operation to finish
    question: How do I wait for a long-running operation to complete?
  phrasing_ops: 53
  slug: google-earth-engine-projects-api
artifact_total: 18
collections:
- collection_type: postman
  name: Google Earth Engine REST Projects API
  slug: postman-google-earth-engine-projects-api
- collection_type: open
  name: Google Earth Engine REST API
  slug: open-earth-engine
- collection_type: open
  name: Google Earth Engine REST Projects API
  slug: open-google-earth-engine-projects-api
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794451880786259
- group: design
  href: https://artifacts.apis.io/google-earth-engine/rules/google-earth-engine-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-earth-engine-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/rules/google-earth-engine-rules.yml
  title: ''
  type: Spectral
  url: rules/google-earth-engine-rules.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/rules/google-earth-engine-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-earth-engine-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/json-ld/google-earth-engine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-earth-engine-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-earth-engine/vocabulary/google-earth-engine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-earth-engine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/data-model/google-earth-engine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-earth-engine-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-earth-engine/cli/google-earth-engine-cli.yml
  title: ''
  type: CLI
  url: cli/google-earth-engine-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-earth-engine/changelog/google-earth-engine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-earth-engine-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/conventions/google-earth-engine-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-earth-engine-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/conventions/google-earth-engine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-earth-engine-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/lifecycle/google-earth-engine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-earth-engine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/errors/google-earth-engine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-earth-engine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-earth-engine/conformance/google-earth-engine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-earth-engine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-earth-engine/llms/google-earth-engine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-earth-engine-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-earth-engine/well-known/google-earth-engine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-earth-engine-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-earth-engine/hosts/google-earth-engine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-earth-engine-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-earth-engine/packages/google-earth-engine-packages.yml
  title: ''
  type: SDKs
  url: packages/google-earth-engine-packages.yml
- group: build
  href: https://artifacts.apis.io/google-earth-engine/packages/google-earth-engine-packages.yml
  title: ''
  type: Packages
  url: packages/google-earth-engine-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-earth-engine/plans/google-earth-engine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-earth-engine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-earth-engine/rate-limits/google-earth-engine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-earth-engine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-earth-engine/finops/google-earth-engine-finops.yml
  title: ''
  type: FinOps
  url: finops/google-earth-engine-finops.yml
- group: company
  title: ''
  type: Website
  url: https://earthengine.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-earth-engine-rest/overview
- group: agent
  href: https://artifacts.apis.io/google-earth-engine/agentic-access/google-earth-engine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-earth-engine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-earth-engine/security/google-earth-engine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-earth-engine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-earth-engine/security/google-earth-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-earth-engine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-earth-engine/authentication/google-earth-engine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-earth-engine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-earth-engine/scopes/google-earth-engine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-earth-engine-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: start
  title: ''
  type: Portal
  url: https://earthengine.google.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/earth-engine/guides/access
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/earth-engine
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/earth-engine/guides/auth
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/earth-engine/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earthengine.google.com/terms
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
  url: https://developers.google.com/earth-engine/help
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/google/earthengine-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/earth-engine/changelog
- group: design
  href: https://artifacts.apis.io/google-earth-engine/json-ld/earth-engine.jsonld
  title: ''
  type: JSONLD
  url: json-ld/earth-engine.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-earth-engine/terms/google-earth-engine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-earth-engine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-earth-engine/eligibility/google-earth-engine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-earth-engine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-earth-engine/ai-preferences/google-earth-engine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-earth-engine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-earth-engine/data-license/google-earth-engine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-earth-engine-data-license.yml
created: '2026-03-13'
description: The Google Earth Engine REST API provides programmatic access to Earth Engine's planetary-scale geospatial analysis platform. You can manage geospatial assets, compute satellite imagery analysis, export images and tables, create map visualizations, and perform large-scale environmental and geospatial computations using petabytes of satellite imagery and geospatial datasets.
finops:
- has_sources: true
  method: derived
  name: Google Earth Engine REST Finops
  primary_unit: subscription
  service_category: ''
  slug: google-earth-engine-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-earth-engine.png
json_schemas:
- name: Earth Engine Asset
  property_count: 12
  slug: earth-engine
jsonld:
- class_count: 12
  name: Earth Engine Context
  property_count: 3
  slug: earth-engine
- class_count: 101
  name: Google Earth Engine Context
  property_count: 210
  slug: google-earth-engine-context
layout: provider
modified: '2026-05-19'
name: Google Earth Engine REST
nav: Providers
network: true
overview: 'Google Earth Engine REST is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Climate, Earth Observation, Environmental, Geospatial, and GIS.


  The Google Earth Engine REST catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Earth Engine REST''s developer surface includes sandbox, CLI, changelog, authentication, developer portal, getting-started guide, documentation, and 41 more developer resources.'
plans:
- name: Google Earth Engine REST Plans Pricing
  plan_count: 4
  slug: google-earth-engine-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: Google Earth Engine REST Rate Limits
  slug: google-earth-engine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Earth Engine REST — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-earth-engine-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Earth Engine REST API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-earth-engine-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Google Earth Engine REST API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 5
  slug: google-earth-engine-spectral-rules
scopes:
- name: Google Earth Engine REST Scopes
  scope_count: 3
  slug: google-earth-engine-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 69.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.57
  coverage:
    artifact_dirs: 44
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 70.9
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 73.6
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
    score: 11.1
screenshot: https://apis.io/screenshots/google-earth-engine/google-earth-engine-2026-06-20T182158.png
security:
- kind: authentication
  name: Google Earth Engine REST Authentication
  slug: google-earth-engine-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Earth Engine REST Domain Security
  slug: google-earth-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Earth Engine REST Vulnerability Disclosure
  slug: google-earth-engine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-earth-engine
tags:
- Climate
- Earth Observation
- Environmental
- Geospatial
- GIS
- Google
- Remote Sensing
- Satellite Imagery
website: https://earthengine.google.com/
---
