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
- description: Machine Control Protocol (MCP) documentation for Foca Upscaler.
  name: Foca Upscaler MCP
  slug: foca-upscaler-mcp
- description: 'Foca Upscaler API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Foca Upscaler API
  slug: focaupscaler-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/focaupscaler-com/plans/focaupscaler-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/focaupscaler-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/focaupscaler-com/rules/focaupscaler-com-rules.yml
  title: ''
  type: Spectral
  url: rules/focaupscaler-com-rules.yml
- group: design
  href: https://artifacts.apis.io/focaupscaler-com/json-ld/focaupscaler-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/focaupscaler-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/focaupscaler-com/vocabulary/focaupscaler-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/focaupscaler-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/focaupscaler-com/data-model/focaupscaler-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/focaupscaler-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/focaupscaler-com/conformance/focaupscaler-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/focaupscaler-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/focaupscaler-com/llms/focaupscaler-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/focaupscaler-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/focaupscaler-com/well-known/focaupscaler-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/focaupscaler-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/focaupscaler-com/hosts/focaupscaler-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/focaupscaler-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/focaupscaler-com/vendors/focaupscaler-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/focaupscaler-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://focaupscaler.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://focaupscaler.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://focaupscaler.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://focaupscaler.com/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://focaupscaler.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://focaupscaler.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/focaupscaler
- group: auth
  href: https://artifacts.apis.io/focaupscaler-com/security/focaupscaler-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/focaupscaler-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://focaupscaler.com/
created: '2026-11-08'
description: Foca Upscaler provides a free AI-powered image upscaler that enhances photos up to 16K resolution with natural detail and faithful texture recovery. The platform also offers tools for old photo restoration and AI image generation, all accessible via a web interface without requiring registration.
image: https://focaupscaler.com/og.png
json_schemas:
- name: GetApiMcpResponse
  property_count: 4
  slug: focaupscaler-com-get-api-mcp-response
jsonld:
- class_count: 1
  name: Focaupscaler Com Context
  property_count: 4
  slug: focaupscaler-com-context
layout: provider
modified: '2026-11-08'
name: Foca Upscaler
nav: Providers
network: true
overview: 'Foca Upscaler is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Image Upscaling, AI Image Enhancement, Graphics Design, E-Commerce, and Architecture.


  The Foca Upscaler catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foca Upscaler''s developer surface includes pricing, documentation, changelog, engineering blog, and 15 more developer resources.'
plans:
- name: Foca Upscaler Plans Pricing
  plan_count: 3
  slug: focaupscaler-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Foca Upscaler API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: focaupscaler-com-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 29.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.71
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 28.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/focaupscaler-com/focaupscaler-com-2026-12-08T210310.png
security:
- kind: domain-security
  name: Foca Upscaler Domain Security
  slug: focaupscaler-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: focaupscaler-com
tags:
- Image Upscaling
- AI Image Enhancement
- Graphics Design
- E-Commerce
- Architecture
website: https://focaupscaler.com/
---
