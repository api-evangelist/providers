---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Server-side REST API for live virtual try‑on, video editing and photo jobs. Provides session management, usage tracking, photo processing, and credit‑based billing.
  name: iKawn Mirror API
  slug: ikawn-mirror-api
- baseURL: https://api.ikawn.com/v1
  baseurl_source: declared
  description: Server-side REST API for live virtual try-on, video editing and photo jobs. Use the hosted browser SDK for streaming. Only pass scoped session credentials to browsers. Live sessions and photo jobs can
  name: iKawn Mirror API API
  slug: ikawn-mirror-api-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/ikawn-com/plans/ikawn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ikawn-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/rules/ikawn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ikawn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/json-ld/ikawn-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ikawn-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ikawn-com/vocabulary/ikawn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ikawn-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/data-model/ikawn-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ikawn-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ikawn-com/changelog/ikawn-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ikawn-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/conventions/ikawn-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ikawn-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/conventions/ikawn-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ikawn-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ikawn-com/authentication/ikawn-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ikawn-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/errors/ikawn-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ikawn-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ikawn-com/conformance/ikawn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ikawn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ikawn-com/llms/ikawn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ikawn-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ikawn-com/well-known/ikawn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ikawn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ikawn-com/hosts/ikawn-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ikawn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ikawn-com/vendors/ikawn-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ikawn-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ikawn.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://platform.ikawn.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://platform.ikawn.com/status/
- group: start
  title: ''
  type: Sandbox
  url: https://platform.ikawn.com/playground
- group: build
  title: ''
  type: SDKs
  url: https://ikawn.com/mirror/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.ikawn.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ikawn.com/mirror/pricing/
- group: start
  title: ''
  type: Login
  url: https://platform.ikawn.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.ikawn.com/documentation/releases
- group: company
  title: ''
  type: Blog
  url: https://ikawn.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.ikawn.com/documentation/mobile#react-native-sdk
- group: docs
  title: ''
  type: APIReference
  url: https://platform.ikawn.com/documentation/api-reference
- group: auth
  href: https://artifacts.apis.io/ikawn-com/security/ikawn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ikawn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://platform.ikawn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.ikawn.com/documentation
created: '2026-12-25'
description: iKawn provides the Mirror live virtual try‑on platform, enabling developers to integrate real‑time 3‑D fitting, photo‑based try‑on, and video editing into e‑commerce, retail kiosks, and agency white‑label solutions. SDKs are available for JavaScript browsers, Swift iOS, and Kotlin Android, supporting Mirror‑1 and Mirror‑Pro‑1 models. The API offers session management, usage tracking, photo processing, and credit‑based billing, with detailed documentation and quick‑start guides for rapid integration.
image: https://platform.ikawn.com/developer-platform-preview-v1.jpg
json_schemas:
- name: CreatePhoto
  property_count: 7
  slug: ikawn-com-create-photo
- name: CreateSession
  property_count: 4
  slug: ikawn-com-create-session
- name: Photo
  property_count: 12
  slug: ikawn-com-photo
- name: SessionList
  property_count: 2
  slug: ikawn-com-session-list
- name: Session
  property_count: 19
  slug: ikawn-com-session
- name: Usage
  property_count: 6
  slug: ikawn-com-usage
jsonld:
- class_count: 8
  name: Ikawn Com Context
  property_count: 39
  slug: ikawn-com-context
layout: provider
modified: '2026-12-25'
name: iKawn
nav: Providers
network: true
overview: 'iKawn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Mirror API API, and 1 more. Tagged areas include Company, Virtual Try-On, SDK, and E-Commerce.


  The iKawn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iKawn''s developer surface includes changelog, authentication, support, sandbox, pricing, engineering blog, getting-started guide, and 23 more developer resources.'
plans:
- name: iKawn Plans Pricing
  plan_count: 6
  slug: ikawn-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: iKawn API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: ikawn-com-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: iKawn Authentication
  slug: ikawn-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iKawn Domain Security
  slug: ikawn-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ikawn-com
tags:
- Company
- Virtual Try-On
- SDK
- E-Commerce
website: https://platform.ikawn.com/
---
