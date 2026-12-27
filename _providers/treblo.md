---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Treblo Agentic Access
  operation_count: 17
  slug: treblo-agentic-access
  summary_line: 17 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.treblo.com
  baseurl_source: declared
  description: The Credits API from Treblo, for credits.
  name: Treblo Credits API
  slug: treblo-credits-api
- baseURL: https://api.treblo.com
  baseurl_source: declared
  description: The Generations API from Treblo, for generations.
  name: Treblo Generations API
  slug: treblo-generations-api
- baseURL: https://api.treblo.com
  baseurl_source: declared
  description: The Health QGALHsXMqd API from Treblo, for health qgalhsxmqd.
  name: Treblo Health QGALHsXMqd API
  slug: treblo-health-qgalhsxmqd-api
- baseURL: https://api.treblo.com
  baseurl_source: declared
  description: The Uploads API from Treblo, for uploads.
  name: Treblo Uploads API
  slug: treblo-uploads-api
artifact_total: 21
asyncapis:
- description: ''
  name: Treblo Webhooks
  slug: treblo-webhooks
common:
- group: design
  href: https://artifacts.apis.io/treblo/asyncapi/treblo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/treblo-webhooks.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://treblo.com/changelog
- group: agent
  href: https://artifacts.apis.io/treblo/agentic-access/treblo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/treblo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/treblo/rate-limits/treblo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/treblo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/treblo/plans/treblo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/treblo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/treblo/rules/treblo-rules.yml
  title: ''
  type: Spectral
  url: rules/treblo-rules.yml
- group: design
  href: https://artifacts.apis.io/treblo/json-ld/treblo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/treblo-context.jsonld
- group: design
  href: https://artifacts.apis.io/treblo/vocabulary/treblo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/treblo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/treblo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/treblo/data-model/treblo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/treblo-data-model.yml
- group: design
  href: https://artifacts.apis.io/treblo/conventions/treblo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/treblo-conventions.yml
- group: design
  href: https://artifacts.apis.io/treblo/conventions/treblo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/treblo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/treblo/authentication/treblo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/treblo-authentication.yml
- group: operate
  href: https://artifacts.apis.io/treblo/lifecycle/treblo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/treblo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.treblo.com/
- group: design
  href: https://artifacts.apis.io/treblo/lifecycle/treblo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/treblo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/treblo/errors/treblo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/treblo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/treblo/conformance/treblo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/treblo-conformance.yml
- group: other
  href: https://artifacts.apis.io/treblo/overlays/treblo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treblo-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/treblo/hosts/treblo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/treblo-hosts.yml
- group: other
  href: https://artifacts.apis.io/treblo/vendors/treblo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/treblo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/treblo/security/treblo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treblo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://treblo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://treblo.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://treblo.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://treblo.com/developers/docs/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://treblo.com/developers/pricing
- group: company
  title: ''
  type: Blog
  url: https://treblo.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://treblo.com/login?redirectUrl=%2Fdevelopers%2Faccount&mode=signup
- group: start
  title: ''
  type: Login
  url: https://treblo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://treblo.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://treblo.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sonauto
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://treblo.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://treblo.com/privacy
created: '2026-12-24'
description: Treblo is an AI music generator from Sonauto, Inc. (Y Combinator) that turns a prompt, lyrics or style tags into full-length songs with vocals and lyrics in any genre, available on the web, iOS and Android. Its developer API at api.treblo.com lets applications generate, extend, cover and inpaint songs, transfer styles from reference audio, split songs into stems, align lyrics, stream audio while it generates and receive signed Standard Webhooks status updates, billed per song in prepaid credits.
image: https://treblo.com/icon-fix-google.png
json_schemas:
- name: PubAPIV2ExtendRequest
  property_count: 19
  slug: treblo-pub-apiv2-extend-request
- name: PubAPIV2InpaintRequest
  property_count: 17
  slug: treblo-pub-apiv2-inpaint-request
- name: PubAPIV3ExtendRequest
  property_count: 23
  slug: treblo-pub-apiv3-extend-request
- name: PubAPIV3GenerateRequest
  property_count: 19
  slug: treblo-pub-apiv3-generate-request
- name: PubAPIV3InpaintRequest
  property_count: 24
  slug: treblo-pub-apiv3-inpaint-request
- name: PubAPIV3ReferenceRequest
  property_count: 27
  slug: treblo-pub-apiv3-reference-request
jsonld:
- class_count: 15
  name: Treblo Context
  property_count: 50
  slug: treblo-context
layout: provider
modified: '2026-12-24'
name: Treblo
nav: Providers
network: true
overview: 'Treblo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Credits API, Generations API, Health QGALHsXMqd API, and 1 more. Tagged areas include Company, Artificial Intelligence, Music, Audio, and Generative AI.


  The Treblo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Treblo''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: Treblo Plans Pricing
  plan_count: 7
  slug: treblo-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Treblo Rate Limits
  slug: treblo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Treblo API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 3
  slug: treblo-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 17.9
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Treblo Authentication
  slug: treblo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Treblo Domain Security
  slug: treblo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: treblo-extend-song
  slug: treblo-extend-song
  url: https://artifacts.apis.io/treblo/skills/treblo-extend-song.md
- name: treblo-generate-song
  slug: treblo-generate-song
  url: https://artifacts.apis.io/treblo/skills/treblo-generate-song.md
- name: treblo-split-stems
  slug: treblo-split-stems
  url: https://artifacts.apis.io/treblo/skills/treblo-split-stems.md
slug: treblo
tags:
- Company
- Artificial Intelligence
- Music
- Audio
- Generative AI
- Song Generation
- Webhook
website: https://treblo.com/
---
