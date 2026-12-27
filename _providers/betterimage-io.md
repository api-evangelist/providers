---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    markdown_negotiation: true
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for BetterImage.io social card generator
  name: BetterImage API
  slug: betterimage-api
- description: 'BetterImage.io API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: BetterImage.io API
  slug: betterimage-io-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/betterimage-io/plans/betterimage-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betterimage-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/betterimage-io/rules/betterimage-io-rules.yml
  title: ''
  type: Spectral
  url: rules/betterimage-io-rules.yml
- group: design
  href: https://artifacts.apis.io/betterimage-io/json-ld/betterimage-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/betterimage-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/betterimage-io/vocabulary/betterimage-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/betterimage-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/betterimage-io/data-model/betterimage-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/betterimage-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/betterimage-io/conformance/betterimage-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/betterimage-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/betterimage-io/llms/betterimage-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betterimage-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/betterimage-io/well-known/betterimage-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/betterimage-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/betterimage-io/hosts/betterimage-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betterimage-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/betterimage-io/vendors/betterimage-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/betterimage-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/betterimage-io/packages/betterimage-io-packages.yml
  title: ''
  type: SDKs
  url: packages/betterimage-io-packages.yml
- group: build
  href: https://artifacts.apis.io/betterimage-io/packages/betterimage-io-packages.yml
  title: ''
  type: Packages
  url: packages/betterimage-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betterimage.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betterimage.io/privacy
- group: start
  title: ''
  type: Login
  url: https://betterimage.io/users/log-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://betterimage.io/social-card-templates/changelog
- group: auth
  href: https://artifacts.apis.io/betterimage-io/security/betterimage-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterimage-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://betterimage.io/
- group: commercial
  href: https://artifacts.apis.io/betterimage-io/terms/betterimage-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betterimage-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betterimage-io/privacy/betterimage-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betterimage-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betterimage-io/eligibility/betterimage-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betterimage-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/betterimage-io/ai-preferences/betterimage-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/betterimage-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/betterimage-io/data-license/betterimage-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/betterimage-io-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: API reference page https://betterimage.io/api provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://betterimage.io/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BetterImage.io provides a free social card generator allowing users to design cards for various platforms, export them in multiple sizes, and create link previews, YouTube thumbnails, squares, stories, and pins without requiring signup. The service focuses on quick, customizable social media visuals for product drops, blog posts, and other content, emphasizing ease of use and no registration barriers.
image: https://betterimage.io/images/og-default-d0f25bc729a5c51ed89469b42ab4c0f0.png?vsn=d
json_schemas:
- name: GetApiV1TemplatesResponse
  property_count: 5
  slug: betterimage-io-get-api-v1-templates-response
- name: GetApiV1UsageResponse
  property_count: 7
  slug: betterimage-io-get-api-v1-usage-response
- name: PostApiV1ImagesRequest
  property_count: 2
  slug: betterimage-io-post-api-v1-images-request
jsonld:
- class_count: 3
  name: Betterimage Io Context
  property_count: 13
  slug: betterimage-io-context
layout: provider
modified: '2026-11-02'
name: BetterImage.io
nav: Providers
network: true
overview: 'BetterImage.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Image Generation, and No Sign Up.


  The BetterImage.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BetterImage.io''s developer surface includes changelog and 22 more developer resources.'
plans:
- name: BetterImage.io Plans Pricing
  plan_count: 2
  slug: betterimage-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: BetterImage.io Rate Limits
  slug: betterimage-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: BetterImage.io API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: betterimage-io-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 33.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.51
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.8
    catalog_earned_first_party: 20.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BetterImage.io Authentication
  slug: betterimage-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BetterImage.io Domain Security
  slug: betterimage-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: betterimage-io
tags:
- Social Media
- Image Generation
- No Sign Up
website: https://betterimage.io/
---
