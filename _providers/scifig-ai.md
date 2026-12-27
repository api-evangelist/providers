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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: SciFig Agentic Access
  operation_count: 18
  slug: scifig-ai-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 1
apis:
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Capabilities API from SciFig — 1 operation(s) for capabilities.
  name: SciFig Capabilities API
  slug: scifig-ai-capabilities-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Charts API from SciFig — 2 operation(s) for charts.
  name: SciFig Charts API
  slug: scifig-ai-charts-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Credits API from SciFig — 1 operation(s) for credits.
  name: SciFig Credits API
  slug: scifig-ai-credits-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Files API from SciFig — 2 operation(s) for files.
  name: SciFig Files API
  slug: scifig-ai-files-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Flowcharts API from SciFig — 2 operation(s) for flowcharts.
  name: SciFig Flowcharts API
  slug: scifig-ai-flowcharts-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Images API from SciFig — 5 operation(s) for images.
  name: SciFig Images API
  slug: scifig-ai-images-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Jobs API from SciFig — 2 operation(s) for jobs.
  name: SciFig Jobs API
  slug: scifig-ai-jobs-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Openapi.json API from SciFig — 1 operation(s) for openapi.json.
  name: SciFig Openapi.json API
  slug: scifig-ai-openapi-json-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Openapi.yaml API from SciFig — 1 operation(s) for openapi.yaml.
  name: SciFig Openapi.yaml API
  slug: scifig-ai-openapi-yaml-api
- baseURL: https://scifig.ai/api/v1
  baseurl_source: declared
  description: The Pricing API from SciFig — 1 operation(s) for pricing.
  name: SciFig Pricing API
  slug: scifig-ai-pricing-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/scifig-ai/capabilities/scifig-ai-capability-edges.yml
  title: SciFig Business Capability Map
  type: CapabilityMap
  url: capabilities/scifig-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scifig-ai/agentic-access/scifig-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scifig-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scifig-ai/rate-limits/scifig-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scifig-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scifig-ai/plans/scifig-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scifig-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/rules/scifig-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/scifig-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/json-ld/scifig-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scifig-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/scifig-ai/vocabulary/scifig-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scifig-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/data-model/scifig-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scifig-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scifig-ai/changelog/scifig-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scifig-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/conventions/scifig-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scifig-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/conventions/scifig-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scifig-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://scifig.ai/privacy
- group: auth
  href: https://artifacts.apis.io/scifig-ai/authentication/scifig-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scifig-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/lifecycle/scifig-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scifig-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/errors/scifig-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scifig-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scifig-ai/conformance/scifig-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scifig-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scifig-ai/llms/scifig-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scifig-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/scifig-ai/well-known/scifig-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scifig-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/scifig-ai/well-known/scifig-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scifig-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scifig-ai/hosts/scifig-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scifig-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/scifig-ai/vendors/scifig-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scifig-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scifig.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://scifig.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scifig.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scifig.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scifig.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://scifig.ai/docs/api/changelog
- group: company
  title: ''
  type: Blog
  url: https://scifig.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://scifig.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/scifig-ai/scopes/scifig-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scifig-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/scifig-ai/security/scifig-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scifig-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scifig-ai/security/scifig-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scifig-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scifig.ai/
created: '2026-11-23'
description: SciFig provides an AI‑powered platform that generates editable scientific illustrations, data‑driven charts, and flowcharts from text, sketches, photos, PDFs, references, or data files. The service targets researchers who need publication‑ready figures for journals, posters, or presentations, offering free credits and paid plans with unlimited credit expiration. Users can refine labels, styles, and export figures as PPTX, SVG, PNG, PDF, EPS, or TIFF while retaining full editability.
image: https://scifig.ai/og/v2/default-en.png
json_schemas:
- name: AdmissionFallback
  property_count: 4
  slug: scifig-ai-admission-fallback
- name: Job
  property_count: 8
  slug: scifig-ai-job
- name: TextDetection
  property_count: 5
  slug: scifig-ai-text-detection
jsonld:
- class_count: 4
  name: Scifig Ai Context
  property_count: 12
  slug: scifig-ai-context
layout: provider
modified: '2026-11-23'
name: SciFig
nav: Providers
network: true
overview: 'SciFig publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Capabilities API, Charts API, Credits API, and 7 more. Tagged areas include Artificial Intelligence, Scientific Figures, Image Generation, Software-as-a-Service, and Company.


  The SciFig catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SciFig''s developer surface includes changelog, authentication, signup flow, pricing, engineering blog, API reference, and 27 more developer resources.'
plans:
- name: SciFig Plans Pricing
  plan_count: 7
  slug: scifig-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: SciFig Rate Limits
  slug: scifig-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: SciFig API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 4
  slug: scifig-ai-rules
scopes:
- name: SciFig Scopes
  scope_count: 8
  slug: scifig-ai-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.54
  coverage:
    artifact_dirs: 29
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SciFig Authentication
  slug: scifig-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SciFig Domain Security
  slug: scifig-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SciFig Vulnerability Disclosure
  slug: scifig-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scifig-ai
tags:
- Artificial Intelligence
- Scientific Figures
- Image Generation
- Software-as-a-Service
- Company
website: https://scifig.ai/
---
