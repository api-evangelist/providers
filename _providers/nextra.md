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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Nextra is the core Next.js plugin and library that provides MDX compilation, file-system page mapping, static image handling, search indexing, syntax highlighting, LaTeX support, and i18n utilities. I
  name: Nextra
  slug: nextra
- description: 'The Nextra Docs Theme (`nextra-theme-docs`) is a full-featured documentation theme built on top of the Nextra core. It provides a configurable sidebar with auto-collapse and nesting, a top navigation '
  name: Nextra Docs Theme
  slug: nextra-theme-docs
- description: The Nextra Blog Theme (`nextra-theme-blog`) provides a minimal, clean blog layout built on Nextra. It supports post listings with tags and dates, RSS feed generation, and basic theming. Blog posts are
  name: Nextra Blog Theme
  slug: nextra-theme-blog
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/nextra/rules/nextra-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nextra-jsonschema-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/nextra/hosts/nextra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nextra-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextra/vendors/nextra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nextra-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/nextra/plans/nextra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nextra/rate-limits/nextra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nextra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nextra/finops/nextra-finops.yml
  title: ''
  type: FinOps
  url: finops/nextra-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://nextra.site/blog
- group: auth
  href: https://artifacts.apis.io/nextra/security/nextra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextra.site
- group: docs
  title: ''
  type: Documentation
  url: https://nextra.site/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nextra.site/docs/guide
- group: build
  title: ''
  type: GitHub
  url: https://github.com/shuding/nextra
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/shuding/nextra/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/shuding/nextra/blob/main/LICENSE
- group: docs
  href: https://artifacts.apis.io/nextra/json-schema/nextra-config-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/nextra-config-schema.json
- group: docs
  href: https://artifacts.apis.io/nextra/json-schema/nextra-theme-docs-config-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/nextra-theme-docs-config-schema.json
- group: docs
  href: https://artifacts.apis.io/nextra/json-schema/nextra-meta-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/nextra-meta-schema.json
- group: design
  href: https://artifacts.apis.io/nextra/json-ld/nextra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextra-context.jsonld
coverage:
  checked: '2026-12-22'
  detail: Nextra provides a documentation framework library, not a public API.
  evidence:
  - status: 200
    url: https://nextra.site/docs
  reason: not-a-software-company
  state: none
created: '2026-03-18'
description: Nextra is an open-source, Next.js-based documentation framework for building fast, modern, and beautifully styled documentation sites. It extends Next.js with MDX support, file-system routing, built-in search powered by Pagefind, syntax highlighting via Rehype Pretty Code, LaTeX rendering, static image optimization, i18n support, and a full-featured docs theme with sidebar, navbar, TOC, dark mode, and breadcrumb navigation.
finops:
- has_sources: false
  method: generated
  name: Nextra Finops
  primary_unit: request
  service_category: API
  slug: nextra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextra.png
json_schemas:
- name: Nextra Configuration
  property_count: 10
  slug: nextra-config
- name: Nextra Meta File
  property_count: 0
  slug: nextra-meta
- name: Nextra Docs Theme Layout Configuration
  property_count: 18
  slug: nextra-theme-docs-config
jsonld:
- class_count: 0
  name: Nextra Context
  property_count: 10
  slug: nextra-context
layout: provider
modified: '2026-10-06'
name: Nextra
nav: Providers
network: true
overview: 'Nextra is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Documentation, MDX, Next.js, Open Source, and Static Site Generator.


  The Nextra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nextra''s developer surface includes engineering blog, documentation, getting-started guide, GitHub presence, changelog, and 13 more developer resources.'
plans:
- name: Nextra Plans Pricing
  plan_count: 3
  slug: nextra-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Nextra Rate Limits
  slug: nextra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Nextra — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: nextra-jsonschema-spectral-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 22.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.7
    catalog_earned_first_party: 0.0
    catalog_gap: 57.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 26.2
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextra/nextra-2026-06-20T190301.png
security:
- kind: domain-security
  name: Nextra Domain Security
  slug: nextra-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nextra
tags:
- Documentation
- MDX
- Next.js
- Open Source
- Static Site Generator
website: https://nextra.site
---
