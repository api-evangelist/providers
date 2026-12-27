---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Music API providing endpoints for tracks, artists, and albums.
  name: Vermillio Music API
  slug: vermillio-music-api
- baseURL: https://auth.cloud.vermill.io
  baseurl_source: declared
  description: Vermillio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Vermillio API
  slug: vermillio-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/vermillio/rules/vermillio-rules.yml
  title: ''
  type: Spectral
  url: rules/vermillio-rules.yml
- group: design
  href: https://artifacts.apis.io/vermillio/json-ld/vermillio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vermillio-context.jsonld
- group: design
  href: https://artifacts.apis.io/vermillio/vocabulary/vermillio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vermillio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vermillio/data-model/vermillio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vermillio-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vermillio/authentication/vermillio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vermillio-authentication.yml
- group: design
  href: https://artifacts.apis.io/vermillio/conformance/vermillio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vermillio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vermillio/well-known/vermillio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vermillio-well-known.yml
- group: other
  href: https://artifacts.apis.io/vermillio/hosts/vermillio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vermillio-hosts.yml
- group: other
  href: https://artifacts.apis.io/vermillio/vendors/vermillio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vermillio-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.vermill.io/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vermill.io/sdk/getting-started.html
- group: auth
  href: https://artifacts.apis.io/vermillio/security/vermillio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vermillio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vermill.io
- group: docs
  title: ''
  type: Documentation
  url: https://vermill.io/traceid-platform/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vermill.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vermill.io/terms-of-service/
coverage:
  checked: '2026-12-25'
  detail: Documentation page provides HTML reference but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.vermill.io/music/api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Vermillio provides a trust layer for AI-generated content, offering protection, guardrails, and attribution services. Their platform helps creators and rights owners monitor, control, and monetize the use of their intellectual property in generative AI applications, ensuring compliance and fair compensation across entertainment, media, and other industries.
image: https://vermill.io/wp-content/uploads/2022/11/Vermillio-Brand_email.png
json_schemas:
- name: GetPartnerAssetDownloadIdResponse
  property_count: 1
  slug: vermillio-get-partner-asset-download-id-response
- name: PostOauth2TokenResponse
  property_count: 4
  slug: vermillio-post-oauth2-token-response
- name: PostPartnerAssetUploadResponse
  property_count: 7
  slug: vermillio-post-partner-asset-upload-response
- name: PostPartnerTrackingActionRequest
  property_count: 4
  slug: vermillio-post-partner-tracking-action-request
- name: PostPartnerTrackingRevenueRequest
  property_count: 5
  slug: vermillio-post-partner-tracking-revenue-request
- name: PostPartnerTrackingUsageRequest
  property_count: 4
  slug: vermillio-post-partner-tracking-usage-request
jsonld:
- class_count: 9
  name: Vermillio Context
  property_count: 22
  slug: vermillio-context
layout: provider
modified: '2026-12-24'
name: Vermillio
nav: Providers
network: true
overview: 'Vermillio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, TrustLayer, Intellectual Property, and Content Protection.


  The Vermillio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vermillio''s developer surface includes authentication, signup flow, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Vermillio API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: vermillio-rules
scopes:
- name: Vermillio Scopes
  scope_count: 0
  slug: vermillio-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 27.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vermillio Authentication
  slug: vermillio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vermillio Domain Security
  slug: vermillio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vermillio
tags:
- Company
- Artificial Intelligence
- TrustLayer
- Intellectual Property
- Content Protection
website: https://vermill.io
---
