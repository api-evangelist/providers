---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ViewMax Studio Agentic Access
  operation_count: 11
  slug: viewmax-studio-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://viewmax.studio
  baseurl_source: declared
  description: Credit balance for the authenticated key.
  name: ViewMax Studio Account API
  slug: viewmax-studio-account-api
- baseURL: https://viewmax.studio
  baseurl_source: declared
  description: Workflows whose inputs are created in the ViewMax web app.
  name: ViewMax Studio Advanced API
  slug: viewmax-studio-advanced-api
- baseURL: https://viewmax.studio
  baseurl_source: declared
  conformant_ops: 2
  description: Public model and voice discovery.
  name: ViewMax Studio Catalog API
  slug: viewmax-studio-catalog-api
- baseURL: https://viewmax.studio
  baseurl_source: declared
  description: Create credit-consuming generation tasks.
  name: ViewMax Studio Generation API
  slug: viewmax-studio-generation-api
- baseURL: https://viewmax.studio
  baseurl_source: declared
  description: Poll generation tasks.
  name: ViewMax Studio Tasks API
  slug: viewmax-studio-tasks-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/viewmax-studio/capabilities/viewmax-studio-capability-edges.yml
  title: ViewMax Studio Business Capability Map
  type: CapabilityMap
  url: capabilities/viewmax-studio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viewmax-studio/agentic-access/viewmax-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viewmax-studio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/viewmax-studio/plans/viewmax-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viewmax-studio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/rules/viewmax-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/viewmax-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/json-ld/viewmax-studio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viewmax-studio-context.jsonld
- group: design
  href: https://artifacts.apis.io/viewmax-studio/vocabulary/viewmax-studio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viewmax-studio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/viewmax-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/data-model/viewmax-studio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viewmax-studio-data-model.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/conventions/viewmax-studio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/viewmax-studio-conventions.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/conventions/viewmax-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viewmax-studio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/viewmax-studio/security/viewmax-studio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/viewmax-studio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/viewmax-studio/authentication/viewmax-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viewmax-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/errors/viewmax-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viewmax-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viewmax-studio/conformance/viewmax-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viewmax-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viewmax-studio/llms/viewmax-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viewmax-studio-llms.txt
- group: auth
  href: https://artifacts.apis.io/viewmax-studio/well-known/viewmax-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/viewmax-studio-security.txt
- group: agent
  href: https://artifacts.apis.io/viewmax-studio/well-known/viewmax-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viewmax-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/viewmax-studio/hosts/viewmax-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viewmax-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/viewmax-studio/vendors/viewmax-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viewmax-studio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viewmax.studio/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viewmax.studio/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://viewmax.studio/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://viewmax.studio/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://viewmax.studio/en/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://viewmax.studio/docs/api
- group: auth
  href: https://artifacts.apis.io/viewmax-studio/scopes/viewmax-studio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/viewmax-studio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/viewmax-studio/security/viewmax-studio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/viewmax-studio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/viewmax-studio/security/viewmax-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viewmax-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viewmax.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://viewmax.studio/mcp
- group: commercial
  href: https://artifacts.apis.io/viewmax-studio/terms/viewmax-studio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viewmax-studio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viewmax-studio/privacy/viewmax-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viewmax-studio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viewmax-studio/eligibility/viewmax-studio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viewmax-studio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/viewmax-studio/data-license/viewmax-studio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viewmax-studio-data-license.yml
created: '2026-11-03'
description: ViewMax Studio offers a free AI-powered video generation platform that creates scripts, voiceovers, captions, and viral video templates. Users can start without a credit card, receiving free credits on signup. The service aims to simplify video content creation for marketing, social media, and personal projects, leveraging artificial intelligence to streamline production and boost engagement.
finops:
- has_sources: true
  method: derived
  name: ViewMax Studio Finops
  primary_unit: subscription
  service_category: ''
  slug: viewmax-studio-finops
  template: false
image: https://viewmax.studio/preview.png
json_schemas:
- name: CreateImageRequest
  property_count: 5
  slug: viewmax-studio-create-image-request
- name: CreateMusicRequest
  property_count: 2
  slug: viewmax-studio-create-music-request
- name: CreateSpeechRequest
  property_count: 3
  slug: viewmax-studio-create-speech-request
- name: CreateVideoRequest
  property_count: 6
  slug: viewmax-studio-create-video-request
- name: ImageModel
  property_count: 6
  slug: viewmax-studio-image-model
- name: MusicModel
  property_count: 6
  slug: viewmax-studio-music-model
- name: ShortsStudioRequest
  property_count: 10
  slug: viewmax-studio-shorts-studio-request
- name: ShortsStudioTask
  property_count: 9
  slug: viewmax-studio-shorts-studio-task
- name: VideoModel
  property_count: 8
  slug: viewmax-studio-video-model
- name: VoiceCatalog
  property_count: 4
  slug: viewmax-studio-voice-catalog
jsonld:
- class_count: 18
  name: Viewmax Studio Context
  property_count: 78
  slug: viewmax-studio-context
layout: provider
modified: '2026-11-03'
name: ViewMax Studio
nav: Providers
network: true
overview: 'ViewMax Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Advanced API, Catalog API, and 2 more. Tagged areas include Company, Artificial Intelligence, Video, Generation, and Marketing.


  The ViewMax Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ViewMax Studio''s developer surface includes authentication, pricing, getting-started guide, API reference, documentation, and 29 more developer resources.'
plans:
- name: ViewMax Studio Plans Pricing
  plan_count: 5
  slug: viewmax-studio-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: ViewMax Studio API Rules
  rule_count: 73
  severity_counts:
    error: 70
    hint: 0
    info: 2
    warn: 1
  slug: viewmax-studio-rules
scopes:
- name: ViewMax Studio Scopes
  scope_count: 4
  slug: viewmax-studio-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.76
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 13.4
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ViewMax Studio Authentication
  slug: viewmax-studio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ViewMax Studio Domain Security
  slug: viewmax-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ViewMax Studio Vulnerability Disclosure
  slug: viewmax-studio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: viewmax-studio-create-and-poll-shorts-studio
  slug: viewmax-studio-create-and-poll-shorts-studio
  url: https://artifacts.apis.io/viewmax-studio/skills/viewmax-studio-create-and-poll-shorts-studio.md
slug: viewmax-studio
tags:
- Company
- Artificial Intelligence
- Video
- Generation
- Marketing
website: https://viewmax.studio/
---
