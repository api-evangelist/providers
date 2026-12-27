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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Supercut Platform API documentation
  name: Platform API
  slug: platform-api
- baseURL: https://api.supercut.ai
  baseurl_source: declared
  description: Supercut API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Supercut API
  slug: supercut-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/supercut-ai/capabilities/supercut-ai-capability-edges.yml
  title: Supercut Business Capability Map
  type: CapabilityMap
  url: capabilities/supercut-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/supercut-ai/plans/supercut-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supercut-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supercut-ai/rules/supercut-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/supercut-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/supercut-ai/json-ld/supercut-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supercut-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/supercut-ai/vocabulary/supercut-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supercut-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/supercut-ai/data-model/supercut-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supercut-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/supercut-ai/changelog/supercut-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/supercut-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://supercut.ai/security
- group: design
  href: https://artifacts.apis.io/supercut-ai/conformance/supercut-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supercut-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supercut-ai/llms/supercut-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supercut-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/supercut-ai/well-known/supercut-ai-vdp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supercut-ai-vdp-security.txt
- group: auth
  href: https://artifacts.apis.io/supercut-ai/well-known/supercut-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supercut-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/supercut-ai/well-known/supercut-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supercut-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/supercut-ai/hosts/supercut-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supercut-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/supercut-ai/vendors/supercut-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supercut-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supercut.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.supercut.ai
- group: auth
  title: ''
  type: Security
  url: https://supercut.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supercut.ai/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://supercut.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://supercut.ai/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://supercut.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://supercut.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://supercut.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://help.supercut.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.supercut.ai/api/platform/v1/docs/
- group: auth
  href: https://artifacts.apis.io/supercut-ai/security/supercut-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supercut-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supercut-ai/security/supercut-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercut-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supercut.ai/
coverage:
  checked: '2026-11-26'
  detail: Documentation page provides HTML only and no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://api.supercut.ai/api/platform/v1/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Supercut provides a screen recording tool for business communication that captures screen and camera on macOS and Windows up to 4K resolution. It enables product, sales, and support teams to record, share, and embed videos, with features such as AI‑generated chapters, summaries, and workflow integration. The service offers enterprise‑grade security compliance including SOC 2, ISO 27001, and GDPR.
image: https://supercut.ai/img/og-image.jpg
json_schemas:
- name: GetV1ImportsResponse
  property_count: 1
  slug: supercut-ai-get-v1-imports-response
- name: GetV1StacksResponse
  property_count: 1
  slug: supercut-ai-get-v1-stacks-response
- name: PatchV1StacksPublicidResponse
  property_count: 1
  slug: supercut-ai-patch-v1-stacks-publicid-response
- name: PostV1ImportsResponse
  property_count: 1
  slug: supercut-ai-post-v1-imports-response
- name: PostV1StacksResponse
  property_count: 1
  slug: supercut-ai-post-v1-stacks-response
- name: PostV1UploadsResponse
  property_count: 1
  slug: supercut-ai-post-v1-uploads-response
jsonld:
- class_count: 52
  name: Supercut Ai Context
  property_count: 35
  slug: supercut-ai-context
layout: provider
modified: '2026-11-26'
name: Supercut
nav: Providers
network: true
overview: 'Supercut is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Screen Recording, Business Communication, Enterprise, and Security.


  The Supercut catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supercut''s developer surface includes changelog, support, engineering blog, pricing, documentation, API reference, and 23 more developer resources.'
plans:
- name: Supercut Plans Pricing
  plan_count: 2
  slug: supercut-ai-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Supercut API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: supercut-ai-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 41.9
  provenance:
    conformance: first-party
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supercut Domain Security
  slug: supercut-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Supercut Trust Center
  slug: supercut-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: supercut-ai
tags:
- Screen Recording
- Business Communication
- Enterprise
- Security
website: https://supercut.ai/
---
