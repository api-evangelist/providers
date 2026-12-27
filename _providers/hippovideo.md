---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public documentation for Hippo Video's platform, covering video creation, editing, and analytics APIs.
  name: Hippo Video API
  slug: hippo-video-api
- baseURL: https://www.hippovideo.io
  baseurl_source: declared
  description: Hippovideo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Hippovideo API
  slug: hippovideo-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/hippovideo/vendors/hippovideo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hippovideo-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/hippovideo/plans/hippovideo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hippovideo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hippovideo/rules/hippovideo-rules.yml
  title: ''
  type: Spectral
  url: rules/hippovideo-rules.yml
- group: design
  href: https://artifacts.apis.io/hippovideo/json-ld/hippovideo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hippovideo-context.jsonld
- group: design
  href: https://artifacts.apis.io/hippovideo/vocabulary/hippovideo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hippovideo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hippovideo/data-model/hippovideo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hippovideo-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hippovideo.io/
- group: design
  href: https://artifacts.apis.io/hippovideo/conformance/hippovideo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hippovideo-conformance.yml
- group: other
  href: https://artifacts.apis.io/hippovideo/hosts/hippovideo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hippovideo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hippovideo.io/terms_of_service.html
- group: operate
  title: ''
  type: Support
  url: https://help.hippovideo.io/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hippovideo.io/privacy_policy.html
- group: commercial
  href: https://www.hippovideo.io/pricing.html
  title: ''
  type: Pricing
  url: https://www.hippovideo.io/pricing.html?utm_source=top-bar&utm_medium=website
- group: start
  title: ''
  type: GettingStarted
  url: https://help.hippovideo.io/support/solutions/articles/19000110219-hippo-video-hubspot-integration-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.hippovideo.io/
- group: auth
  href: https://artifacts.apis.io/hippovideo/security/hippovideo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hippovideo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hippovideo/security/hippovideo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hippovideo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hippovideo.io
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host.
  evidence:
  - status: 404
    url: https://api.hippovideo.io/openapi.json
  - status: 404
    url: https://api.hippovideo.io/openapi.yaml
  - status: 404
    url: https://api.hippovideo.io/swagger.json
  - status: 404
    url: https://api.hippovideo.io/v1/openapi.json
  - status: 404
    url: https://api.hippovideo.io/api-docs
  - status: 404
    url: https://api.hippovideo.io/docs
  - status: 404
    url: https://api.hippovideo.io/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hippovideo provides an AI‑powered video creation platform that lets businesses generate personalized video content at scale. Users can create sales pitches, marketing videos, customer‑support clips, and internal communications using text‑to‑video, document‑to‑video, and AI avatar technologies. The service offers SDKs and APIs for video generation, editing, playback, and analytics, supporting multilingual output and integration with CRM and marketing tools.
image: https://www.hippovideo.io/images/home-2024/og-img.jpg
json_schemas:
- name: GetApiV1MeVideoCategoriesResponse
  property_count: 7
  slug: hippovideo-get-api-v1-me-video-categories-response
- name: PostApiV1AuthNewResponse
  property_count: 3
  slug: hippovideo-post-api-v1-auth-new-response
- name: PostApiV1MeVideoImportResponse
  property_count: 6
  slug: hippovideo-post-api-v1-me-video-import-response
jsonld:
- class_count: 3
  name: Hippovideo Context
  property_count: 14
  slug: hippovideo-context
layout: provider
modified: '2026-12-03'
name: Hippovideo
nav: Providers
network: true
overview: 'Hippovideo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Artificial Intelligence, Marketing, Sales, and Customer Service.


  The Hippovideo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hippovideo''s developer surface includes support, pricing, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Hippovideo Plans Pricing
  plan_count: 10
  slug: hippovideo-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hippovideo API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hippovideo-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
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
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hippovideo/hippovideo-2026-12-08T214728.png
security:
- kind: domain-security
  name: Hippovideo Domain Security
  slug: hippovideo-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Hippovideo Trust Center
  slug: hippovideo-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: hippovideo
tags:
- Video
- Artificial Intelligence
- Marketing
- Sales
- Customer Service
- Company
website: https://www.hippovideo.io
---
