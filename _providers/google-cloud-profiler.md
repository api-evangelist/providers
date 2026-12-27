---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Google Cloud Profiler Agentic Access
  operation_count: 4
  slug: google-cloud-profiler-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://cloudprofiler.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Profiler — 4 operation(s) for projects.
  name: Google Cloud Profiler Projects API
  phrasing_intents:
  - id: cloudprofiler.projects.profiles.list
    intent: List collected profiles
    question: Which CPU and heap profiles have been collected for my project?
  - id: cloudprofiler.projects.profiles.create
    intent: Start an online profile collection
    question: How do I start a new online CPU profile for a deployment?
  - id: cloudprofiler.projects.profiles.patch
    intent: Update an online profile's bytes
    question: Can I upload more profile data to an online profile after it started?
  - id: cloudprofiler.projects.profiles.createOffline
    intent: Create an offline profile
    question: How do I upload a profile collected offline into Cloud Profiler?
  phrasing_ops: 4
  slug: google-cloud-profiler-projects-api
artifact_total: 16
collections:
- collection_type: postman
  name: Google Cloud Profiler Projects API
  slug: postman-google-cloud-profiler-projects-api
- collection_type: open
  name: Google Cloud Profiler Projects API
  slug: open-google-cloud-profiler-projects-api
- collection_type: open
  name: Google Cloud Profiler API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/rules/google-cloud-profiler-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-profiler-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/rules/google-cloud-profiler-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-profiler-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/json-ld/google-cloud-profiler-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-profiler-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/vocabulary/google-cloud-profiler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-profiler-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-profiler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/data-model/google-cloud-profiler-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-profiler-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-profiler/changelog/google-cloud-profiler-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-profiler-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/conventions/google-cloud-profiler-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-profiler-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/lifecycle/google-cloud-profiler-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-profiler-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/errors/google-cloud-profiler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-profiler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/conformance/google-cloud-profiler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-profiler-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-profiler/llms/google-cloud-profiler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-profiler-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-profiler/well-known/google-cloud-profiler-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-profiler-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-profiler/well-known/google-cloud-profiler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-profiler-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-profiler/hosts/google-cloud-profiler-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-profiler-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-profiler/packages/google-cloud-profiler-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-profiler-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-profiler/packages/google-cloud-profiler-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-profiler-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S67443197:1794450190634561
- group: auth
  href: https://artifacts.apis.io/google-cloud-profiler/scopes/google-cloud-profiler-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-profiler-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-profiler/authentication/google-cloud-profiler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-profiler-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-profiler/plans/google-cloud-profiler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-profiler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-profiler/rate-limits/google-cloud-profiler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-profiler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-profiler/finops/google-cloud-profiler-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-profiler-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-profiler/capabilities/google-cloud-profiler-capability-edges.yml
  title: Google Cloud Profiler Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-profiler-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-profiler/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-profiler/agentic-access/google-cloud-profiler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-profiler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-profiler/security/google-cloud-profiler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-profiler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-profiler/security/google-cloud-profiler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-profiler-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/profiler
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/profiler/docs/about-profiler
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/profiler/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/products/observability/pricing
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
  url: https://docs.cloud.google.com/profiler/docs/release-notes
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.cloud.google.com/profiler/quotas
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/profiler/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-profiler/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-profiler/terms/google-cloud-profiler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-profiler-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-profiler/eligibility/google-cloud-profiler-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-profiler-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-profiler/ai-preferences/google-cloud-profiler-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-profiler-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-profiler/data-license/google-cloud-profiler-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-profiler-data-license.yml
created: '2026-03-13'
description: Google Cloud Profiler is a statistical, low-overhead profiling service that continuously monitors CPU usage and memory allocation in production applications. It attributes resource consumption to specific source code sections, supports Go, Java, Node.js, and Python, and provides flame graph visualizations for identifying performance bottlenecks with less than 5 percent overhead.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Profiler Finops
  primary_unit: ''
  service_category: ''
  slug: google-cloud-profiler-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-profiler.png
jsonld:
- class_count: 5
  name: Google Cloud Profiler Context
  property_count: 13
  slug: google-cloud-profiler-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Profiler
nav: Providers
network: true
overview: 'Google Cloud Profiler is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include CPU, Flame Graphs, Google Cloud, Memory, and Observability.


  The Google Cloud Profiler catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Profiler''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 42 more developer resources.'
plans:
- name: Google Cloud Profiler Plans Pricing
  plan_count: 1
  slug: google-cloud-profiler-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Google Cloud Profiler Rate Limits
  slug: google-cloud-profiler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Profiler — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-profiler-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Google Cloud Profiler API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-profiler-rules
scopes:
- name: Google Cloud Profiler Scopes
  scope_count: 3
  slug: google-cloud-profiler-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.1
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
    base: 65.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.05
  coverage:
    artifact_dirs: 46
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 63.4
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 69.1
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
screenshot: https://apis.io/screenshots/google-cloud-profiler/google-cloud-profiler-2026-06-20T182130.png
security:
- kind: authentication
  name: Google Cloud Profiler Authentication
  slug: google-cloud-profiler-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Profiler Domain Security
  slug: google-cloud-profiler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Profiler Vulnerability Disclosure
  slug: google-cloud-profiler-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: upload-offline-profile
  slug: google-cloud-profiler-upload-offline-profile
  url: https://artifacts.apis.io/google-cloud-profiler/skills/google-cloud-profiler-upload-offline-profile.md
slug: google-cloud-profiler
tags:
- CPU
- Flame Graphs
- Google Cloud
- Memory
- Observability
- Performance
- Profiling
website: https://www.google.com/
---
