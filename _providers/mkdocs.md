---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/mkdocs/vendor-facets/mkdocs-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/mkdocs-vendor-facets.yml
- group: auth
  href: https://artifacts.apis.io/mkdocs/security/mkdocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mkdocs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mkdocs.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.mkdocs.org/user-guide/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mkdocs.org/getting-started/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mkdocs/mkdocs
- group: docs
  href: https://artifacts.apis.io/mkdocs/json-schema/mkdocs-config-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mkdocs-config-schema.json
- group: docs
  href: https://artifacts.apis.io/mkdocs/json-schema/mkdocs-plugin-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mkdocs-plugin-schema.json
- group: design
  href: https://artifacts.apis.io/mkdocs/json-ld/mkdocs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mkdocs-context.jsonld
created: '2026-03-18'
description: MkDocs is a fast, simple, and beautiful static site generator designed for building project documentation from Markdown source files. Written in Python, it reads a single YAML configuration file (mkdocs.yml) and converts a directory of Markdown documents into a self-contained static HTML site. MkDocs supports multiple built-in themes (mkdocs, readthedocs), a rich plugin ecosystem via Python entry points, live-reloading development server, and one-command deployment to GitHub Pages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mkdocs.png
json_schemas:
- name: MkDocs Configuration
  property_count: 30
  slug: mkdocs-config
- name: MkDocs Plugin
  property_count: 6
  slug: mkdocs-plugin
jsonld:
- class_count: 0
  name: Mkdocs Context
  property_count: 7
  slug: mkdocs-context
layout: provider
modified: '2026-04-28'
name: MkDocs
nav: Providers
network: true
overview: 'MkDocs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Documentation, Markdown, Open Source, Python, and Static Site Generator.


  The MkDocs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MkDocs'' developer surface includes documentation, getting-started guide, GitHub presence, and 6 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: MkDocs — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: mkdocs-jsonschema-spectral-rules
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.3
    catalog_earned_first_party: 0.0
    catalog_gap: 79.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mkdocs/mkdocs-2026-06-20T185621.png
security:
- kind: domain-security
  name: MkDocs Domain Security
  slug: mkdocs-domain-security
  summary_line: TLSv1.3
slug: mkdocs
tags:
- Documentation
- Markdown
- Open Source
- Python
- Static Site Generator
website: https://www.mkdocs.org
---
