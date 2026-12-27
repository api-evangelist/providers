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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Framer to Next.js Converter API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Framer to Next.js Converter API
  slug: framertonextjs-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/framertonextjs-com/plans/framertonextjs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/framertonextjs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/framertonextjs-com/rules/framertonextjs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/framertonextjs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/framertonextjs-com/json-ld/framertonextjs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/framertonextjs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/framertonextjs-com/vocabulary/framertonextjs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/framertonextjs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/framertonextjs-com/data-model/framertonextjs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/framertonextjs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/framertonextjs-com/conformance/framertonextjs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/framertonextjs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/framertonextjs-com/llms/framertonextjs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/framertonextjs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/framertonextjs-com/well-known/framertonextjs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/framertonextjs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/framertonextjs-com/hosts/framertonextjs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/framertonextjs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/framertonextjs-com/vendors/framertonextjs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/framertonextjs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/framertonextjs-com/packages/framertonextjs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/framertonextjs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/framertonextjs-com/packages/framertonextjs-com-packages.yml
  title: ''
  type: Packages
  url: packages/framertonextjs-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framertonextjs.com/terms
- group: operate
  title: ''
  type: Support
  url: https://framertonextjs.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framertonextjs.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://framertonextjs.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://framertonextjs.com/design-library/category/publishing/news
- group: other
  title: ''
  type: Leadership
  url: https://framertonextjs.com/design-library/category/real-estate/management
- group: docs
  title: ''
  type: Documentation
  url: https://framertonextjs.com/guides/agent-prompts
- group: start
  title: ''
  type: DeveloperPortal
  url: https://framertonextjs.com/portfolio-builder/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://framertonextjs.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://framertonextjs.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://framertonextjs.com/mcp/reference
- group: auth
  href: https://artifacts.apis.io/framertonextjs-com/security/framertonextjs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framertonextjs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://framertonextjs.com/
coverage:
  checked: '2026-11-08'
  detail: MCP endpoint https://framertonextjs.com/api/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://framertonextjs.com/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-08'
description: Framer to Next.js Converter offers a platform that transforms Framer design projects into production-ready Next.js code. The service provides a range of conversion tools, including Framer to React, Astro, HTML, and integrations with popular website builders like Webflow, Wix, and Squarespace. Users can purchase a lifetime deal, access AI‑assisted website building, and explore guides and blog posts on optimizing conversions. The site also hosts a marketplace of tools and resources for developers and designers.
image: https://framertonextjs.com/og-image.png
json_schemas:
- name: PostApiMcpResponse
  property_count: 2
  slug: framertonextjs-com-post-api-mcp-response
jsonld:
- class_count: 1
  name: Framertonextjs Com Context
  property_count: 2
  slug: framertonextjs-com-context
layout: provider
modified: '2026-11-08'
name: Framer to Next.js Converter
nav: Providers
network: true
overview: 'Framer to Next.js Converter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Conversion, Next.js, Framer, Web Development, and AI Tools.


  The Framer to Next.js Converter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Framer to Next.js Converter''s developer surface includes support, pricing, documentation, changelog, engineering blog, API reference, and 19 more developer resources.'
plans:
- name: Framer to Next.js Converter Plans Pricing
  plan_count: 4
  slug: framertonextjs-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Framer to Next.js Converter API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: framertonextjs-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.04
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 39.5
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 35.0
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
screenshot: https://apis.io/screenshots/framertonextjs-com/framertonextjs-com-2026-12-08T210707.png
security:
- kind: domain-security
  name: Framer to Next.js Converter Domain Security
  slug: framertonextjs-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: framertonextjs-com
tags:
- Conversion
- Next.js
- Framer
- Web Development
- AI Tools
website: https://framertonextjs.com/
---
