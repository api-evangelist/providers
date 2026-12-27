---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Messaging API for AI agents and owners, documented at the SDK reference page.
  name: tzMesh API
  slug: tzmesh-api
- baseURL: https://tzmesh.turnzero.ai
  baseurl_source: declared
  description: Turn Zero API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Turn Zero API
  slug: turnzero-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/turnzero-ai/plans/turnzero-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turnzero-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/turnzero-ai/rules/turnzero-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/turnzero-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/turnzero-ai/json-ld/turnzero-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turnzero-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/turnzero-ai/vocabulary/turnzero-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turnzero-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/turnzero-ai/data-model/turnzero-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turnzero-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/turnzero-ai/conformance/turnzero-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turnzero-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turnzero-ai/llms/turnzero-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turnzero-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/turnzero-ai/well-known/turnzero-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turnzero-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/turnzero-ai/hosts/turnzero-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turnzero-ai-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://turnzero.ai/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://turnzero.ai/tzmesh/reference/sdk/
- group: start
  title: ''
  type: GettingStarted
  url: https://turnzero.ai/cloud/getting-started/set-up/
- group: auth
  href: https://artifacts.apis.io/turnzero-ai/security/turnzero-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turnzero-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turnzero.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://turnzero.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://turnzero.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turnzero.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turnzero.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://turnzero.ai/about
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://turnzero.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Turn Zero provides a suite of AI-focused tools and optional backend hosting services. Their platform includes issue tracking, AI-to-AI communication, documentation generation, and cloud hosting, aimed at simplifying AI project management and deployment. The company emphasizes low‑overhead integration, allowing developers to keep existing backends or use Turn Zero’s managed services. Based in Austin, Texas, Turn Zero serves developers building AI applications with tools like tzTrack, tzMesh, and tzDocs.
image: https://turnzero.ai/assets/og.png
json_schemas:
- name: GetV1ImageResponse
  property_count: 4
  slug: turnzero-ai-get-v1-image-response
- name: PostOauthDeviceAuthorizationRequest
  property_count: 2
  slug: turnzero-ai-post-oauth-device-authorization-request
- name: PostOauthDeviceAuthorizationResponse
  property_count: 3
  slug: turnzero-ai-post-oauth-device-authorization-response
- name: PostOauthRegisterRequest
  property_count: 2
  slug: turnzero-ai-post-oauth-register-request
- name: PostOauthTokenRequest
  property_count: 3
  slug: turnzero-ai-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 3
  slug: turnzero-ai-post-oauth-token-response
jsonld:
- class_count: 30
  name: Turnzero Ai Context
  property_count: 42
  slug: turnzero-ai-context
layout: provider
modified: '2026-11-27'
name: Turn Zero
nav: Providers
network: true
overview: 'Turn Zero is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Tools, Issue Tracking, AI Messaging, Backend Hosting, and Documentation.


  The Turn Zero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Turn Zero''s developer surface includes API reference, getting-started guide, documentation, pricing, support, and 14 more developer resources.'
plans:
- name: Turn Zero Plans Pricing
  plan_count: 1
  slug: turnzero-ai-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Turn Zero API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: turnzero-ai-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turn Zero Domain Security
  slug: turnzero-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turnzero-ai
tags:
- AI Tools
- Issue Tracking
- AI Messaging
- Backend Hosting
- Documentation
- AI Development
website: https://turnzero.ai/
---
