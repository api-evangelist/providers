---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://translateimage.io/api
  baseurl_source: declared
  description: REST API documented on the TranslateImage developer page. The /translate-api page describes four POST endpoints (/api/translate, /api/ocr, /api/image-to-text, /api/remove-text) that accept an image an
  name: TranslateImage API
  slug: translateimage-io-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/translateimage-io/rate-limits/translateimage-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/translateimage-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/translateimage-io/plans/translateimage-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/translateimage-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/rules/translateimage-io-rules.yml
  title: ''
  type: Spectral
  url: rules/translateimage-io-rules.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/json-ld/translateimage-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/translateimage-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/translateimage-io/vocabulary/translateimage-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/translateimage-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/translateimage-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/data-model/translateimage-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/translateimage-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/translateimage-io/changelog/translateimage-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/translateimage-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/conventions/translateimage-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/translateimage-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/translateimage-io/authentication/translateimage-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/translateimage-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/translateimage-io/scopes/translateimage-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/translateimage-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/lifecycle/translateimage-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/translateimage-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/errors/translateimage-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/translateimage-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/translateimage-io/conformance/translateimage-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/translateimage-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/translateimage-io/overlays/translateimage-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/translateimage-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/translateimage-io/llms/translateimage-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/translateimage-io-llms.txt
- group: build
  href: https://artifacts.apis.io/translateimage-io/mcp/translateimage-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/translateimage-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/translateimage-io/mcp/translateimage-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/translateimage-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/translateimage-io/well-known/translateimage-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/translateimage-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/translateimage-io/hosts/translateimage-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/translateimage-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/translateimage-io/vendors/translateimage-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/translateimage-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/translateimage-io/packages/translateimage-io-packages.yml
  title: ''
  type: SDKs
  url: packages/translateimage-io-packages.yml
- group: build
  href: https://artifacts.apis.io/translateimage-io/packages/translateimage-io-packages.yml
  title: ''
  type: Packages
  url: packages/translateimage-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/translateimage-io/security/translateimage-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/translateimage-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://translateimage.io
- group: docs
  title: ''
  type: Documentation
  url: https://translateimage.io/translate-api
- group: docs
  title: ''
  type: APIReference
  url: https://translateimage.io/translate-api
- group: commercial
  title: ''
  type: Pricing
  url: https://translateimage.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://translateimage.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://translateimage.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://translateimage.io/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://translateimage.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://translateimage.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TranslateImage
- group: operate
  title: ''
  type: Support
  url: https://translateimage.io/faq
created: '2026-12-24'
description: TranslateImage is an AI-based image translation service that detects and translates text inside photos, manga pages, product images, screenshots and scanned documents while preserving the surrounding layout. The platform offers translation into over 130 languages, OCR text extraction, watermark and text removal, and batch processing, and exposes its functionality through a web app, a Chrome extension, a REST API, an MCP server, and an agent skill for developers and automation use cases.
image: https://translateimage.io/og-image.png
json_schemas:
- name: PostApiTranslateRequest
  property_count: 3
  slug: translateimage-io-post-api-translate-request
jsonld:
- class_count: 1
  name: Translateimage Io Context
  property_count: 3
  slug: translateimage-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at translateimage.io over HTTP requiring OAuth; 8 tools listed.
  name: TranslateImage MCP Server
  slug: translateimage
modified: '2026-12-24'
name: TranslateImage
nav: Providers
network: true
overview: 'TranslateImage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Image Translation, OCR, Text Removal, Machine Translation, and Manga.


  The TranslateImage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TranslateImage''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: TranslateImage Plans Pricing
  plan_count: 5
  slug: translateimage-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: TranslateImage Rate Limits
  slug: translateimage-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: TranslateImage API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: translateimage-io-rules
scopes:
- name: TranslateImage Scopes
  scope_count: 8
  slug: translateimage-io-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 44.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.42
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TranslateImage Authentication
  slug: translateimage-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: TranslateImage Domain Security
  slug: translateimage-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: translate-image
  slug: translateimage-io-translate-image
  url: https://artifacts.apis.io/translateimage-io/skills/translateimage-io-translate-image.md
slug: translateimage-io
tags:
- Image Translation
- OCR
- Text Removal
- Machine Translation
- Manga
- Localization
- Chrome Extension
- MCP
- REST API
website: https://translateimage.io
---
