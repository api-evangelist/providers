---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Lexu.io provides AI‑powered creative generation APIs as described in its developer documentation.
  name: Lexu API
  slug: lexu-api
- description: 'Lexu.io API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Lexu.io API
  slug: lexu-io-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/lexu-io/capabilities/lexu-io-capability-edges.yml
  title: Lexu.io Business Capability Map
  type: CapabilityMap
  url: capabilities/lexu-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lexu-io/plans/lexu-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexu-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lexu-io/rules/lexu-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lexu-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lexu-io/json-ld/lexu-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lexu-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lexu-io/vocabulary/lexu-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lexu-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lexu-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lexu-io/data-model/lexu-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lexu-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lexu-io/changelog/lexu-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lexu-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lexu.io/.well-known/security-policy.txt
- group: design
  href: https://artifacts.apis.io/lexu-io/conformance/lexu-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexu-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lexu-io/well-known/lexu-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexu-io-security.txt
- group: auth
  href: https://artifacts.apis.io/lexu-io/well-known/lexu-io-lexu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexu-io-lexu-security.txt
- group: agent
  href: https://artifacts.apis.io/lexu-io/well-known/lexu-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexu-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexu-io/hosts/lexu-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexu-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexu-io/vendors/lexu-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexu-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lexu.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lexu.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lexu.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.lexu.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.lexu.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lexu.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lexu.io/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/lexu-io/security/lexu-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lexu-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexu-io/security/lexu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexu-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexu.io/
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.lexu.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Lexu.io is an AI‑powered creative studio based in Egypt, offering a suite of generative tools for video, image, audio and text. Users can create cinematic videos, product photos, ads, songs, voice‑overs and more using models like Seedance 2.5, Veo 3.1, Kling, GPT‑Image and Nano Banana, all accessible via a unified web interface. The platform provides free monthly credits, pay‑as‑you‑go pricing, and supports Arabic and English inputs, targeting creators, marketers and developers seeking AI‑enhanced content.
image: https://www.lexu.io/images/og-lexu-en.jpg
json_schemas:
- name: DeleteV1KeysCurrentResponse
  property_count: 1
  slug: lexu-io-delete-v1-keys-current-response
- name: GetV1GenerationsIdResponse
  property_count: 5
  slug: lexu-io-get-v1-generations-id-response
- name: GetV1LedgerResponse
  property_count: 1
  slug: lexu-io-get-v1-ledger-response
- name: PostV1GenerationsRequest
  property_count: 3
  slug: lexu-io-post-v1-generations-request
- name: PostV1GenerationsResponse
  property_count: 5
  slug: lexu-io-post-v1-generations-response
- name: PostV1StudioJobsRequest
  property_count: 3
  slug: lexu-io-post-v1-studio-jobs-request
jsonld:
- class_count: 8
  name: Lexu Io Context
  property_count: 12
  slug: lexu-io-context
layout: provider
modified: '2026-11-15'
name: Lexu.io
nav: Providers
network: true
overview: 'Lexu.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative Studio, Video Generation, Image Generation, and Audio Generation.


  The Lexu.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lexu.io''s developer surface includes changelog, pricing, documentation, getting-started guide, and 21 more developer resources.'
plans:
- name: Lexu.io Plans Pricing
  plan_count: 5
  slug: lexu-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lexu.io API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: lexu-io-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 17.9
      score: 24.0
      weight: 0.15
    base: 28.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 6.3
    discoverability: 57.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexu-io/lexu-io-2026-12-08T224528.png
security:
- kind: domain-security
  name: Lexu.io Domain Security
  slug: lexu-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lexu.io Vulnerability Disclosure
  slug: lexu-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lexu-io
tags:
- Artificial Intelligence
- Creative Studio
- Video Generation
- Image Generation
- Audio Generation
- Egypt
website: https://lexu.io/
---
