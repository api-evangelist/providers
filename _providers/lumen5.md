---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Lumen5 Agentic Access
  operation_count: 15
  slug: lumen5-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- description: The Video Creation API from Lumen5 — 13 operation(s) for video creation.
  name: Lumen5 Video Creation API
  phrasing_intents:
  - id: v1_video_creation_blueprints_list
    intent: List video creation blueprints
    question: What video templates can I use to turn my content into videos?
  - id: v1_video_creation_brand_kits_list
    intent: List brand kits
    question: Which brand kits are available for video creation?
  - id: v1_video_creation_projects_list
    intent: List video creation projects
    question: Which video projects can I put videos into?
  - id: v1_video_creation_recipes_list
    intent: List video recipes
    question: What kinds of video can I request?
  - id: v1_video_creation_requests_list
    intent: List video creation requests
    question: Which video creation requests have I made?
  - id: v1_video_creation_requests_create
    intent: Create a video creation request
    question: How do I turn my content into a video?
  - id: v1_video_creation_requests_retrieve
    intent: Get a video creation request
    question: What's the status of a video request I made?
  - id: v1_video_creation_resolve_create
    intent: Validate a video request without creating it
    question: Can I check what a video request would store before I send it?
  phrasing_ops: 15
  slug: lumen5-video-creation-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/lumen5/capabilities/lumen5-capability-edges.yml
  title: Lumen5 Business Capability Map
  type: CapabilityMap
  url: capabilities/lumen5-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumen5/agentic-access/lumen5-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumen5-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lumen5/rules/lumen5-rules.yml
  title: ''
  type: Spectral
  url: rules/lumen5-rules.yml
- group: design
  href: https://artifacts.apis.io/lumen5/json-ld/lumen5-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumen5-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumen5/vocabulary/lumen5-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumen5-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lumen5/data-model/lumen5-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumen5-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumen5/conventions/lumen5-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lumen5-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumen5/conventions/lumen5-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumen5-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumen5/errors/lumen5-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumen5-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumen5/conformance/lumen5-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumen5-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumen5/well-known/lumen5-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumen5-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumen5/hosts/lumen5-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumen5-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumen5/vendors/lumen5-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumen5-vendors.yml
- group: build
  href: https://artifacts.apis.io/lumen5/packages/lumen5-packages.yml
  title: ''
  type: SDKs
  url: packages/lumen5-packages.yml
- group: build
  href: https://artifacts.apis.io/lumen5/packages/lumen5-packages.yml
  title: ''
  type: Packages
  url: packages/lumen5-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://lumen5.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumen5.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.lumen5.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lumen5.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumen5.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://lumen5.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lumen5.com/developers/api/
- group: docs
  title: ''
  type: Documentation
  url: https://help.lumen5.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lumen5
- group: auth
  href: https://artifacts.apis.io/lumen5/authentication/lumen5-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumen5-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumen5/security/lumen5-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumen5-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumen5.com/
- group: commercial
  href: https://artifacts.apis.io/lumen5/terms/lumen5-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumen5-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumen5/privacy/lumen5-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumen5-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumen5/eligibility/lumen5-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumen5-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lumen5/ai-preferences/lumen5-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lumen5-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lumen5/data-license/lumen5-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumen5-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Lumen5 developer pages load content via JavaScript, preventing machine-readable discovery.
  evidence:
  - status: 200
    url: https://lumen5.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Lumen5 is an AI-powered video creation platform that enables anyone, without training or experience, to easily create engaging video content within minutes. It automates the video production process, helping marketers, creators, and businesses produce videos at scale for social media, ads, and internal communications.
image: https://cdn.lumen5.com/lumen5-site-images/og-image.png
jsonld:
- class_count: 25
  name: Lumen5 Context
  property_count: 36
  slug: lumen5-context
layout: provider
modified: '2026-10-26'
name: Lumen5
nav: Providers
network: true
overview: 'Lumen5 publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Video Creation API. Tagged areas include Company.


  The Lumen5 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumen5''s developer surface includes support, pricing, documentation, authentication, and 28 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Lumen5 API Rules
  rule_count: 9
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 0
  slug: lumen5-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.17
  coverage:
    artifact_dirs: 28
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 19.7
    contract_quality: 51.7
    developer_ergonomics: 41.9
    discoverability: 46.4
    operational_transparency: 19.0
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumen5/lumen5-2026-11-03T135113.png
security:
- kind: authentication
  name: Lumen5 Authentication
  slug: lumen5-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lumen5 Domain Security
  slug: lumen5-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lumen5
tags:
- Company
website: https://lumen5.com/
---
