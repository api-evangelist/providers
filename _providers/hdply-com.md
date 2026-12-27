---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for hdply services
  name: hdply API
  slug: hdply-api
- baseURL: https://api.app.hdply.com
  baseurl_source: declared
  description: 'hdply-com API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: hdply-com API
  slug: hdply-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/hdply-com/plans/hdply-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hdply-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hdply-com/rules/hdply-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hdply-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hdply-com/json-ld/hdply-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hdply-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hdply-com/vocabulary/hdply-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hdply-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hdply-com/data-model/hdply-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hdply-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hdply-com/authentication/hdply-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hdply-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hdply-com/conformance/hdply-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hdply-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hdply-com/llms/hdply-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hdply-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hdply-com/well-known/hdply-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hdply-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hdply-com/hosts/hdply-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hdply-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hdply.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hdply.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://hdply.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://hdply.com/guides/
- group: auth
  href: https://artifacts.apis.io/hdply-com/security/hdply-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hdply-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hdply.com/
coverage:
  checked: '2026-11-11'
  detail: The provider's API documentation is HTML pages without any published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://hdply.com/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: hdply provides a free static HTML hosting service that lets users paste HTML code or upload an .html file and receive an immediate shareable subdomain link. The service is aimed at individuals creating personal pages, portfolios, prototypes, landing pages, reports, mockups, and small event pages, with no installation, signup, or credit card required. Pages are hidden from search engines by default and can be kept indefinitely with a free account.
image: https://hdply.com/og-image.png
json_schemas:
- name: PatchV1ProjectsIdSettingsRequest
  property_count: 1
  slug: hdply-com-patch-v1-projects-id-settings-request
- name: PostV1ProjectsRequest
  property_count: 1
  slug: hdply-com-post-v1-projects-request
- name: PutV1ProjectsIdHtmlRequest
  property_count: 1
  slug: hdply-com-put-v1-projects-id-html-request
jsonld:
- class_count: 3
  name: Hdply Com Context
  property_count: 3
  slug: hdply-com-context
layout: provider
modified: '2026-11-11'
name: hdply-com
nav: Providers
network: true
overview: 'hdply-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Static Hosting, HTML Hosting, Free Hosting, Landing Pages, and Portfolio.


  The hdply-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  hdply-com''s developer surface includes authentication, pricing, documentation, and 13 more developer resources.'
plans:
- name: hdply-com Plans Pricing
  plan_count: 3
  slug: hdply-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: hdply-com API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: hdply-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hdply-com/hdply-com-2026-12-08T214018.png
security:
- kind: authentication
  name: hdply-com Authentication
  slug: hdply-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hdply-com Domain Security
  slug: hdply-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hdply-com
tags:
- Static Hosting
- HTML Hosting
- Free Hosting
- Landing Pages
- Portfolio
- Prototypes
- Documentation
website: https://hdply.com/
---
