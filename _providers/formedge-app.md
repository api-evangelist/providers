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
    auth_clarity: bearer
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FormEdge provides a no-code form builder platform with AI assistance, offering endpoints for form creation, submission, and management as documented in the developer portal.
  name: FormEdge API
  slug: formedge-api
- baseURL: https://admin-api.formedge.app
  baseurl_source: declared
  description: 'Value Inc. API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Value Inc. API
  slug: formedge-app-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/formedge-app/plans/formedge-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formedge-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formedge-app/rules/formedge-app-rules.yml
  title: ''
  type: Spectral
  url: rules/formedge-app-rules.yml
- group: design
  href: https://artifacts.apis.io/formedge-app/json-ld/formedge-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formedge-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/formedge-app/vocabulary/formedge-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formedge-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formedge-app/data-model/formedge-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formedge-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/formedge-app/conformance/formedge-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formedge-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formedge-app/well-known/formedge-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formedge-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/formedge-app/hosts/formedge-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formedge-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/formedge-app/vendors/formedge-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formedge-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formedge.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://tenant.formedge.app/signup
- group: auth
  title: ''
  type: Security
  url: https://formedge.app/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formedge.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://formedge.app/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://formedge.app/en/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formedge.app/developers
- group: auth
  href: https://artifacts.apis.io/formedge-app/security/formedge-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formedge-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formedge.app/
created: '2026-11-08'
description: FormEdge（フォームエッジ）は、お店や事務所の1ページのホームページと、問い合わせ・予約・申込・アンケート・求人応募フォームを無料で作成・公開できるサービスです。テンプレートを選んで AI に指示するだけで最短1分、スマホだけで完成。無料プランからすぐに利用開始でき、カード決済や通知機能も備えています。
image: https://formedge.app/opengraph-image?0ddbfff89fa46588
json_schemas:
- name: PutApiExtV1BrandingSettingsRequest
  property_count: 2
  slug: formedge-app-put-api-ext-v1-branding-settings-request
- name: PutApiExtV1BrandingSettingsResponse
  property_count: 3
  slug: formedge-app-put-api-ext-v1-branding-settings-response
jsonld:
- class_count: 2
  name: Formedge App Context
  property_count: 3
  slug: formedge-app-context
layout: provider
modified: '2026-11-08'
name: Value Inc.
nav: Providers
network: true
overview: 'Value Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Form Builder, Artificial Intelligence, and Japanese.


  The Value Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Value Inc.''s developer surface includes signup flow, pricing, documentation, and 15 more developer resources.'
plans:
- name: Value Inc. Plans Pricing
  plan_count: 4
  slug: formedge-app-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Value Inc. API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: formedge-app-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formedge-app/formedge-app-2026-12-08T210458.png
security:
- kind: domain-security
  name: Value Inc. Domain Security
  slug: formedge-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: formedge-app
tags:
- Company
- No-Code
- Form Builder
- Artificial Intelligence
- Japanese
website: https://formedge.app/
---
