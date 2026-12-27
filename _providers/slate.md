---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Slate is an open-source static site generator for creating beautiful, three-panel API documentation from Markdown files. Originally created by Robert Lord in 2013 at TripIt and later maintained by the
  name: Slate
  slug: slate
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/slate/plans/slate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/slate/rate-limits/slate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slate/finops/slate-finops.yml
  title: ''
  type: FinOps
  url: finops/slate-finops.yml
- group: company
  title: ''
  type: Website
  url: https://slatedocs.github.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slate-magazine
- group: build
  title: Slate GitHub Repository
  type: GitHub
  url: https://github.com/slatedocs/slate
- group: start
  title: Slate Live Demo
  type: LiveDemo
  url: https://slatedocs.github.io/slate/
- group: other
  title: Slate Docker Image
  type: Docker
  url: https://hub.docker.com/r/slatedocs/slate
- group: start
  title: Slate Getting Started Wiki
  type: GettingStarted
  url: https://github.com/slatedocs/slate/wiki#getting-started
- group: docs
  title: Slate Using Natively
  type: Documentation
  url: https://github.com/slatedocs/slate/wiki/Using-Slate-Natively
- group: docs
  title: Slate Using Docker
  type: Documentation
  url: https://github.com/slatedocs/slate/wiki/Using-Slate-in-Docker
- group: docs
  title: Slate Using Vagrant
  type: Documentation
  url: https://github.com/slatedocs/slate/wiki/Using-Slate-in-Vagrant
- group: other
  title: Slate in the Wild
  type: Customers
  url: https://github.com/slatedocs/slate/wiki/Slate-in-the-Wild
- group: docs
  title: Rouge Supported Languages
  type: Reference
  url: https://github.com/rouge-ruby/rouge/wiki/List-of-supported-languages-and-lexers
- group: build
  title: Slate npm Package (slate-tools)
  type: npm
  url: https://www.npmjs.com/package/slate-tools
- group: commercial
  title: Slate License (Apache 2.0)
  type: License
  url: https://github.com/slatedocs/slate/blob/main/LICENSE
- group: operate
  title: Slate Discussions
  type: Forums
  url: https://github.com/slatedocs/slate/discussions
- group: operate
  title: Slate Changelog
  type: ChangeLog
  url: https://github.com/slatedocs/slate/blob/main/CHANGELOG.md
- group: docs
  href: https://artifacts.apis.io/slate/json-schema/slate-frontmatter-schema.json
  title: Slate Frontmatter JSON Schema
  type: JSONSchema
  url: json-schema/slate-frontmatter-schema.json
- group: design
  href: https://artifacts.apis.io/slate/json-ld/slate-context.jsonld
  title: Slate JSON-LD Context
  type: JSONLD
  url: json-ld/slate-context.jsonld
- group: design
  href: https://artifacts.apis.io/slate/json-structure/slate-frontmatter-structure.json
  title: Slate Frontmatter Structure
  type: JSONStructure
  url: json-structure/slate-frontmatter-structure.json
- group: build
  href: https://artifacts.apis.io/slate/examples/slate-frontmatter-example.json
  title: Slate Frontmatter Example
  type: Examples
  url: examples/slate-frontmatter-example.json
- group: design
  href: https://artifacts.apis.io/slate/vocabulary/slate-vocabulary.yml
  title: Slate Vocabulary
  type: Vocabulary
  url: vocabulary/slate-vocabulary.yml
created: '2026-03-18'
description: Slate is an open-source tool for creating beautiful, three-panel API documentation from Markdown. Built on Ruby and Middleman, Slate renders a left-side navigation menu, a center documentation panel, and a right-side code sample panel. It supports multiple language tabs, full-text search, GitHub Pages deployment, and over 100 syntax-highlighted languages.
examples:
- key_count: 3
  name: Slate Frontmatter Example
  slug: slate-frontmatter-example
finops:
- has_sources: false
  method: generated
  name: Slate Finops
  primary_unit: request
  service_category: API
  slug: slate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slate.png
json_schemas:
- name: Slate Frontmatter Configuration
  property_count: 9
  slug: slate-frontmatter
json_structures:
- name: Slate Frontmatter Structure
  property_count: 0
  slug: slate-frontmatter-structure
jsonld:
- class_count: 0
  name: Slate Context
  property_count: 7
  slug: slate-context
layout: provider
modified: '2026-09-16'
name: Slate
nav: Providers
network: true
overview: 'Slate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Documentation, Developer Tools, Documentation, Markdown, and Ruby.


  The Slate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slate''s developer surface includes GitHub presence, getting-started guide, documentation, changelog, code examples, and 18 more developer resources.'
plans:
- name: Slate Plans Pricing
  plan_count: 3
  slug: slate-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Slate Rate Limits
  slug: slate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Slate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: slate-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 25.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 24.3
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 24.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slate/slate-2026-06-20T194025.png
slug: slate
tags:
- API Documentation
- Developer Tools
- Documentation
- Markdown
- Ruby
- Static Site Generator
- Three-Panel
website: https://slatedocs.github.io
---
