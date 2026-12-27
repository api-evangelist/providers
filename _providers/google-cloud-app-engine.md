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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Google Cloud App Engine Agentic Access
  operation_count: 59
  slug: google-cloud-app-engine-agentic-access
  summary_line: 59 operations · 35 acting
api_count: 2
apis:
- baseURL: https://appengine.googleapis.com
  baseurl_source: declared
  description: The Apps API from Google Cloud App Engine — 2 operation(s) for apps.
  name: Google Cloud App Engine Apps API
  phrasing_intents:
  - id: appengine.apps.listRuntimes
    intent: List runtimes available to an app
    question: Which runtime versions can I deploy my App Engine app on?
  - id: appengine.apps.get
    intent: Get an App Engine application
    question: What is the serving status of my App Engine app?
  - id: appengine.apps.patch
    intent: Update an App Engine application
    question: How do I change the default cookie expiration on my app?
  - id: appengine.apps.create
    intent: Create an App Engine application
    question: How do I create a new App Engine app for a project?
  - id: appengine.apps.repair
    intent: Recreate missing App Engine features
    question: My App Engine app is missing its service account or storage bucket, can I recreate them?
  - id: appengine.apps.authorizedDomains.list
    intent: List domains I administer
    question: Which custom domains am I allowed to administer on my App Engine app?
  - id: appengine.apps.operations.list
    intent: List long-running operations
    question: How do I see the progress of long-running operations on my app?
  - id: appengine.apps.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished?
  phrasing_ops: 40
  slug: google-cloud-app-engine-apps-api
- baseURL: https://appengine.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud App Engine — 11 operation(s) for projects.
  name: Google Cloud App Engine Projects API
  phrasing_intents:
  - id: appengine.projects.locations.applications.patch
    intent: Update an App Engine application's settings
    question: How do I change the default cookie expiration on my App Engine app?
  - id: appengine.projects.locations.applications.authorizedCertificates.create
    intent: Upload an SSL certificate
    question: How do I upload my own SSL certificate to App Engine?
  - id: appengine.projects.locations.applications.authorizedCertificates.list
    intent: List SSL certificates on an application
    question: Which SSL certificates can I administer on my App Engine app?
  - id: appengine.projects.locations.applications.authorizedCertificates.delete
    intent: Delete an SSL certificate
    question: How do I remove an expired SSL certificate from my app?
  - id: appengine.projects.locations.applications.authorizedCertificates.get
    intent: Get one SSL certificate
    question: What domains and expiry date does one of my app's certificates have?
  - id: appengine.projects.locations.applications.authorizedCertificates.patch
    intent: Renew or rename an SSL certificate
    question: How do I renew an SSL certificate with newer certificate data?
  - id: appengine.projects.locations.applications.authorizedDomains.list
    intent: List domains I can administer
    question: Which domains am I authorized to administer on my App Engine app?
  - id: appengine.projects.locations.applications.services.patch
    intent: Update a service's traffic split or labels
    question: How do I set traffic split weights across the versions of a service?
  phrasing_ops: 19
  slug: google-cloud-app-engine-projects-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Cloud App Engine Admin Applications API
  slug: postman-google-cloud-app-engine-applications-api
- collection_type: postman
  name: Google Cloud App Engine Admin Applications Apps API
  slug: postman-google-cloud-app-engine-apps-api
- collection_type: postman
  name: Google Cloud App Engine Admin Applications Instances API
  slug: postman-google-cloud-app-engine-instances-api
- collection_type: postman
  name: Google Cloud App Engine Admin Applications Versions API
  slug: postman-google-cloud-app-engine-versions-api
- collection_type: open
  name: Google Cloud App Engine Admin API
  slug: open-appengine
- collection_type: open
  name: Google Cloud App Engine Admin Applications API
  slug: open-google-cloud-app-engine-applications-api
- collection_type: open
  name: Google Cloud App Engine Admin Applications Apps API
  slug: open-google-cloud-app-engine-apps-api
- collection_type: open
  name: Google Cloud App Engine Admin Applications Instances API
  slug: open-google-cloud-app-engine-instances-api
- collection_type: open
  name: Google Cloud App Engine Admin Applications Versions API
  slug: open-google-cloud-app-engine-versions-api
common:
- group: agent
  href: https://artifacts.apis.io/google-cloud-app-engine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/rules/google-cloud-app-engine-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-app-engine-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/rules/google-cloud-app-engine-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-app-engine-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/json-ld/google-cloud-app-engine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-app-engine-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/vocabulary/google-cloud-app-engine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-app-engine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/data-model/google-cloud-app-engine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-app-engine-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-app-engine/cli/google-cloud-app-engine-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-app-engine-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-app-engine/changelog/google-cloud-app-engine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-app-engine-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/conventions/google-cloud-app-engine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-app-engine-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/appengine/docs/standard/lifecycle/support-schedule
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/lifecycle/google-cloud-app-engine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-app-engine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/errors/google-cloud-app-engine-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-app-engine-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/errors/google-cloud-app-engine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-app-engine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/conformance/google-cloud-app-engine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-app-engine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-app-engine/llms/google-cloud-app-engine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-app-engine-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-app-engine/well-known/google-cloud-app-engine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-app-engine-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-app-engine/well-known/google-cloud-app-engine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-app-engine-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-app-engine/hosts/google-cloud-app-engine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-app-engine-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-app-engine/packages/google-cloud-app-engine-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-app-engine-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-app-engine/packages/google-cloud-app-engine-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-app-engine-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1105075889:1794444137846786
- group: commercial
  href: https://artifacts.apis.io/google-cloud-app-engine/plans/google-cloud-app-engine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-app-engine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-app-engine/rate-limits/google-cloud-app-engine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-app-engine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-app-engine/finops/google-cloud-app-engine-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-app-engine-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-app-engine/capabilities/google-cloud-app-engine-capability-edges.yml
  title: Google Cloud App Engine Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-app-engine-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-app-engine/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-app-engine/agentic-access/google-cloud-app-engine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-app-engine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-app-engine/security/google-cloud-app-engine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-app-engine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-app-engine/security/google-cloud-app-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-app-engine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-app-engine/authentication/google-cloud-app-engine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-app-engine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-app-engine/scopes/google-cloud-app-engine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-app-engine-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/appengine
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/appengine/docs/admin-api/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/appengine/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/appengine/pricing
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
  url: https://cloud.google.com/appengine/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-app-engine/json-ld/appengine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appengine-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-app-engine/terms/google-cloud-app-engine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-app-engine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-app-engine/eligibility/google-cloud-app-engine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-app-engine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-app-engine/ai-preferences/google-cloud-app-engine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-app-engine-ai-preferences.yml
created: '2026-03-13'
description: Google Cloud App Engine is a fully managed, serverless platform for developing and hosting web applications at scale. It supports popular programming languages and provides built-in services and APIs such as NoSQL datastores, memcache, and a user authentication API, allowing developers to focus on writing code without managing the underlying infrastructure.
finops:
- has_sources: true
  method: derived
  name: Google Cloud App Engine Finops
  primary_unit: instance hour
  service_category: ''
  slug: google-cloud-app-engine-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-app-engine.png
json_schemas:
- name: Google Cloud App Engine Application
  property_count: 10
  slug: appengine-application
jsonld:
- class_count: 11
  name: Appengine Context
  property_count: 3
  slug: appengine-context
- class_count: 56
  name: Google Cloud App Engine Context
  property_count: 197
  slug: google-cloud-app-engine-context
layout: provider
modified: '2026-05-19'
name: Google Cloud App Engine
nav: Providers
network: true
overview: 'Google Cloud App Engine is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Apps API and Projects API. Tagged areas include App Engine, Compute, Google Cloud, Platform-as-a-Service, and Serverless.


  The Google Cloud App Engine catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud App Engine''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud App Engine Plans Pricing
  plan_count: 15
  slug: google-cloud-app-engine-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Google Cloud App Engine Rate Limits
  slug: google-cloud-app-engine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud App Engine — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-app-engine-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Google Cloud App Engine API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 8
    warn: 4
  slug: google-cloud-app-engine-rules
scopes:
- name: Google Cloud App Engine Scopes
  scope_count: 3
  slug: google-cloud-app-engine-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.3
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
    base: 69.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.34
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 72.7
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 73.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/google-cloud-app-engine/google-cloud-app-engine-2026-06-20T182039.png
security:
- kind: authentication
  name: Google Cloud App Engine Authentication
  slug: google-cloud-app-engine-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud App Engine Domain Security
  slug: google-cloud-app-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud App Engine Vulnerability Disclosure
  slug: google-cloud-app-engine-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: manage-app-engine-versions
  slug: google-cloud-app-engine-manage-versions
  url: https://artifacts.apis.io/google-cloud-app-engine/skills/google-cloud-app-engine-manage-versions.md
slug: google-cloud-app-engine
tags:
- App Engine
- Compute
- Google Cloud
- Platform-as-a-Service
- Serverless
- Web Applications
website: https://www.google.com/
---
