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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Nyckel Agentic Access
  operation_count: 27
  slug: nyckel-agentic-access
  summary_line: 27 operations · 18 acting
api_count: 3
apis:
- description: The CspReports API from Nyckel, for cspreports.
  name: Nyckel Csp Reports API
  slug: nyckel-cspreports-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The Fields API from Nyckel, for fields.
  name: Nyckel Fields API
  slug: nyckel-fields-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The Invoke API from Nyckel, for invoke.
  name: Nyckel Invoke API
  slug: nyckel-invoke-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The Labels API from Nyckel, for labels.
  name: Nyckel Labels API
  slug: nyckel-labels-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The Samples API from Nyckel, for samples.
  name: Nyckel Samples API
  slug: nyckel-samples-api
- description: The TrainerStream API from Nyckel, for trainerstream.
  name: Nyckel Trainer Stream API
  slug: nyckel-trainerstream-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The V1Functions API from Nyckel, for v1functions.
  name: Nyckel V1Functions API
  slug: nyckel-v1functions-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The V1FunctionSummaries API from Nyckel, for v1functionsummaries.
  name: Nyckel V1Function Summaries API
  slug: nyckel-v1functionsummaries-api
- baseURL: https://www.nyckel.com
  baseurl_source: declared
  description: The V1Search API from Nyckel, for v1search.
  name: Nyckel V1Search API
  slug: nyckel-v1search-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/nyckel/agentic-access/nyckel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nyckel-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nyckel/rate-limits/nyckel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nyckel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nyckel/plans/nyckel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyckel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nyckel/rules/nyckel-rules.yml
  title: ''
  type: Spectral
  url: rules/nyckel-rules.yml
- group: design
  href: https://artifacts.apis.io/nyckel/json-ld/nyckel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nyckel-context.jsonld
- group: design
  href: https://artifacts.apis.io/nyckel/vocabulary/nyckel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nyckel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nyckel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nyckel/data-model/nyckel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nyckel-data-model.yml
- group: design
  href: https://artifacts.apis.io/nyckel/conventions/nyckel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nyckel-conventions.yml
- group: design
  href: https://artifacts.apis.io/nyckel/conventions/nyckel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nyckel-conventions.yml
- group: design
  href: https://artifacts.apis.io/nyckel/lifecycle/nyckel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nyckel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nyckel/errors/nyckel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nyckel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nyckel/conformance/nyckel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nyckel-conformance.yml
- group: other
  href: https://artifacts.apis.io/nyckel/overlays/nyckel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nyckel-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nyckel/llms/nyckel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyckel-llms.txt
- group: auth
  href: https://artifacts.apis.io/nyckel/well-known/nyckel-viasocket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyckel-viasocket-security.txt
- group: agent
  href: https://artifacts.apis.io/nyckel/well-known/nyckel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nyckel-well-known.yml
- group: other
  href: https://artifacts.apis.io/nyckel/hosts/nyckel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nyckel-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyckel/vendors/nyckel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nyckel-vendors.yml
- group: build
  href: https://artifacts.apis.io/nyckel/packages/nyckel-packages.yml
  title: ''
  type: SDKs
  url: packages/nyckel-packages.yml
- group: build
  href: https://artifacts.apis.io/nyckel/packages/nyckel-packages.yml
  title: ''
  type: Packages
  url: packages/nyckel-packages.yml
- group: auth
  href: https://artifacts.apis.io/nyckel/security/nyckel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyckel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nyckel.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.nyckel.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.nyckel.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nyckel.com/docs/get-started/
- group: company
  title: ''
  type: Blog
  url: https://www.nyckel.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nyckelai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nyckel.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.nyckel.com/get-started?sourceType=Header
- group: operate
  title: ''
  type: Support
  url: https://www.nyckel.com/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nyckel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nyckel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nyckel.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nyckelai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@nyckelai
created: '2026-12-23'
description: Nyckel is a Y Combinator-backed machine learning platform that lets developers create hosted machine learning functions which classify, detect, search and predict from images, text, structured data and multimodal inputs through a simple REST API. Developers define the task, labels and examples while Nyckel handles model selection, training, optimization, hosting and deployment, using foundation models for initial predictions and improving accuracy over time from annotated production samples.
image: https://www.nyckel.com/assets/images/important/nyckel-cover.webp
json_schemas:
- name: FunctionOutput
  property_count: 7
  slug: nyckel-function-output
- name: Function
  property_count: 5
  slug: nyckel-function
- name: Label
  property_count: 4
  slug: nyckel-label
- name: Sample
  property_count: 6
  slug: nyckel-sample
- name: WritableFunction
  property_count: 4
  slug: nyckel-writable-function
- name: WritableSample
  property_count: 4
  slug: nyckel-writable-sample
jsonld:
- class_count: 27
  name: Nyckel Context
  property_count: 33
  slug: nyckel-context
layout: provider
modified: '2026-12-23'
name: Nyckel
nav: Providers
network: true
overview: 'Nyckel publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Csp Reports API, Fields API, Invoke API, and 6 more. Tagged areas include Company, Machine Learning, Artificial Intelligence, Image Classification, and Text Classification.


  The Nyckel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nyckel''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 29 more developer resources.'
plans:
- name: Nyckel Plans Pricing
  plan_count: 4
  slug: nyckel-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Nyckel Rate Limits
  slug: nyckel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Nyckel API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: nyckel-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.2
    developer_ergonomics: 43.6
    discoverability: 80.4
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 77.8
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Nyckel Authentication
  slug: nyckel-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nyckel Domain Security
  slug: nyckel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: nyckel-build-classifier
  slug: nyckel-build-classifier
  url: https://artifacts.apis.io/nyckel/skills/nyckel-build-classifier.md
- name: nyckel-improve-from-feedback
  slug: nyckel-improve-from-feedback
  url: https://artifacts.apis.io/nyckel/skills/nyckel-improve-from-feedback.md
- name: nyckel-search-function
  slug: nyckel-search-function
  url: https://artifacts.apis.io/nyckel/skills/nyckel-search-function.md
slug: nyckel
tags:
- Company
- Machine Learning
- Artificial Intelligence
- Image Classification
- Text Classification
- Object Detection
- Computer Vision
- Similarity Search
website: https://www.nyckel.com
---
