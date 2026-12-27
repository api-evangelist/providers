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
  band_gated_from: agent-native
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
    dry_run_mode: true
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
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Google Cloud Eventarc Agentic Access
  operation_count: 66
  slug: google-cloud-eventarc-agentic-access
  summary_line: 66 operations · 37 acting
api_count: 1
apis:
- baseURL: https://eventarc.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Eventarc — 5 operation(s) for projects.
  name: Google Cloud Eventarc Projects API
  phrasing_intents:
  - id: eventarc.projects.locations.getGoogleChannelConfig
    intent: Get the Google Cloud Channel config
    question: What Google Cloud Channel config is set up for my project?
  - id: eventarc.projects.locations.updateGoogleChannelConfig
    intent: Update the Google Cloud Channel config
    question: Can I change the Google Cloud Channel config for a location?
  - id: eventarc.projects.locations.get
    intent: Get a location
    question: Which regions and zones does Eventarc support?
  - id: eventarc.projects.locations.list
    intent: List supported locations
    question: Which regions and zones can I use for Eventarc?
  - id: eventarc.projects.locations.providers.get
    intent: Get an Eventarc provider
    question: What details are returned for one Eventarc provider?
  - id: eventarc.projects.locations.providers.list
    intent: List Eventarc providers
    question: Which providers are available for Eventarc in my region?
  - id: eventarc.projects.locations.enrollments.patch
    intent: Update an enrollment
    question: Can I change the destination of an existing enrollment?
  - id: eventarc.projects.locations.enrollments.delete
    intent: Delete an enrollment
    question: How do I stop an enrollment from delivering events?
  phrasing_ops: 66
  slug: google-cloud-eventarc-projects-api
artifact_total: 16
collections:
- collection_type: postman
  name: Google Cloud Eventarc Projects API
  slug: postman-google-cloud-eventarc-projects-api
- collection_type: open
  name: Google Cloud Eventarc Projects API
  slug: open-google-cloud-eventarc-projects-api
- collection_type: open
  name: Google Cloud Eventarc API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/rules/google-cloud-eventarc-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-eventarc-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/rules/google-cloud-eventarc-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-eventarc-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/json-ld/google-cloud-eventarc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-eventarc-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/vocabulary/google-cloud-eventarc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-eventarc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-eventarc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/data-model/google-cloud-eventarc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-eventarc-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-eventarc/cli/google-cloud-eventarc-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-eventarc-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-eventarc/changelog/google-cloud-eventarc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-eventarc-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/conventions/google-cloud-eventarc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-eventarc-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/conventions/google-cloud-eventarc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-eventarc-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/lifecycle/google-cloud-eventarc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-eventarc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/errors/google-cloud-eventarc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-eventarc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/conformance/google-cloud-eventarc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-eventarc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-eventarc/llms/google-cloud-eventarc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-eventarc-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-eventarc/well-known/google-cloud-eventarc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-eventarc-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-eventarc/hosts/google-cloud-eventarc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-eventarc-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-eventarc/packages/google-cloud-eventarc-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-eventarc-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-eventarc/packages/google-cloud-eventarc-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-eventarc-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-936399807:1794450182852702
- group: auth
  href: https://artifacts.apis.io/google-cloud-eventarc/scopes/google-cloud-eventarc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-eventarc-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-eventarc/authentication/google-cloud-eventarc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-eventarc-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-eventarc/plans/google-cloud-eventarc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-eventarc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-eventarc/rate-limits/google-cloud-eventarc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-eventarc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-eventarc/finops/google-cloud-eventarc-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-eventarc-finops.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/eventarc
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-eventarc/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-eventarc/agentic-access/google-cloud-eventarc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-eventarc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-eventarc/security/google-cloud-eventarc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-eventarc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-eventarc/security/google-cloud-eventarc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-eventarc-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/eventarc
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/eventarc/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/eventarc/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/eventarc/pricing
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
  url: https://cloud.google.com/eventarc/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-eventarc/json-ld/json-ld.json
  title: ''
  type: JSONLD
  url: json-ld/json-ld.json
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-eventarc/terms/google-cloud-eventarc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-eventarc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-eventarc/eligibility/google-cloud-eventarc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-eventarc-eligibility.yml
created: '2026-03-13'
description: Google Cloud Eventarc is a fully managed eventing service that allows you to build event-driven architectures by routing events from Google Cloud services, SaaS applications, and custom sources to target destinations. Eventarc supports both standard and advanced editions, providing scalable, serverless event routing with built-in security, authorization, observability, and error handling.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Eventarc Finops
  primary_unit: million events published
  service_category: ''
  slug: google-cloud-eventarc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-eventarc.png
jsonld:
- class_count: 59
  name: Google Cloud Eventarc Context
  property_count: 110
  slug: google-cloud-eventarc-context
layout: provider
modified: '2026-11-11'
name: Google Cloud Eventarc
nav: Providers
network: true
overview: 'Google Cloud Eventarc is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Event-Driven, Event, Google Cloud, Messaging, and Serverless.


  The Google Cloud Eventarc catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Eventarc''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 39 more developer resources.'
plans:
- name: Google Cloud Eventarc Plans Pricing
  plan_count: 7
  slug: google-cloud-eventarc-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: Google Cloud Eventarc Rate Limits
  slug: google-cloud-eventarc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Eventarc — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-eventarc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Eventarc API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-eventarc-rules
scopes:
- name: Google Cloud Eventarc Scopes
  scope_count: 1
  slug: google-cloud-eventarc-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 72.9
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
    base: 69.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.92
  coverage:
    artifact_dirs: 42
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 78.6
  previous_composite: 72.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-eventarc/google-cloud-eventarc-2026-06-20T182110.png
security:
- kind: authentication
  name: Google Cloud Eventarc Authentication
  slug: google-cloud-eventarc-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Eventarc Domain Security
  slug: google-cloud-eventarc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Eventarc Vulnerability Disclosure
  slug: google-cloud-eventarc-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: manage-eventarc-triggers
  slug: google-cloud-eventarc-manage-triggers
  url: https://artifacts.apis.io/google-cloud-eventarc/skills/google-cloud-eventarc-manage-triggers.md
slug: google-cloud-eventarc
tags:
- Event-Driven
- Event
- Google Cloud
- Messaging
- Serverless
- Triggers
website: https://cloud.google.com/eventarc
---
