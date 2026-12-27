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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zudoku Agentic Access
  operation_count: 6
  slug: zudoku-agentic-access
  summary_line: 6 operations
api_count: 6
apis:
- baseURL: https://zudoku.dev
  baseurl_source: spec
  description: Zudoku is an open-source, developer-first API documentation framework built by Zuplo. It uses a file-based configuration model (zudoku.config.ts) to generate interactive API documentation from OpenAPI
  name: Zudoku Configuration API
  slug: configuration-api
- baseURL: https://zudoku.dev
  baseurl_source: spec
  description: OpenAPI document references for generating API documentation.
  name: Zudoku API References API
  slug: zudoku-api-references-api
- baseURL: https://zudoku.dev
  baseurl_source: spec
  description: Authentication provider configuration.
  name: Zudoku Authentication API
  slug: zudoku-authentication-api
- baseURL: https://zudoku.dev
  baseurl_source: spec
  description: Site navigation and sidebar configuration.
  name: Zudoku Navigation API
  slug: zudoku-navigation-api
- baseURL: https://zudoku.dev
  baseurl_source: spec
  description: Plugin registration and configuration.
  name: Zudoku Plugins API
  slug: zudoku-plugins-api
- baseURL: https://zudoku.dev
  baseurl_source: spec
  description: Theme, branding, and visual customization.
  name: Zudoku Theming API
  slug: zudoku-theming-api
artifact_total: 24
collections:
- collection_type: open
  name: Zudoku Configuration API References API
  slug: open-zudoku-api-references-api
- collection_type: open
  name: Zudoku Configuration API References Authentication API
  slug: open-zudoku-authentication-api
- collection_type: open
  name: Zudoku API References Configuration API
  slug: open-zudoku-configuration-api
- collection_type: open
  name: Zudoku Configuration API References Navigation API
  slug: open-zudoku-navigation-api
- collection_type: open
  name: Zudoku Configuration API References Plugins API
  slug: open-zudoku-plugins-api
- collection_type: open
  name: Zudoku Configuration API References Theming API
  slug: open-zudoku-theming-api
common:
- group: commercial
  href: https://artifacts.apis.io/zudoku/plans/zudoku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zudoku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zudoku/rate-limits/zudoku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zudoku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zudoku/finops/zudoku-finops.yml
  title: ''
  type: FinOps
  url: finops/zudoku-finops.yml
- group: other
  href: https://artifacts.apis.io/zudoku/capabilities/zudoku-capability-edges.yml
  title: Zudoku Business Capability Map
  type: CapabilityMap
  url: capabilities/zudoku-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.zudoku.dev/
- group: agent
  href: https://artifacts.apis.io/zudoku/agentic-access/zudoku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zudoku-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zudoku/security/zudoku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zudoku-domain-security.yml
- group: docs
  title: Quickstart | Zudoku
  type: Documentation
  url: https://zudoku.dev/docs/quickstart
- group: auth
  title: Overview | Zudoku
  type: Authentication
  url: https://zudoku.dev/docs/configuration/authentication
- group: build
  title: Sentry | Zudoku
  type: Integrations
  url: https://zudoku.dev/docs/configuration/sentry
- group: docs
  title: Static Files | Zudoku
  type: Guide
  url: https://zudoku.dev/docs/guides/static-files
- group: docs
  title: API Reference | Zudoku
  type: APIReference
  url: https://zudoku.dev/docs/configuration/api-reference
- group: other
  title: API Catalog | Zudoku
  type: APICatalog
  url: https://zudoku.dev/docs/configuration/api-catalog
- group: build
  title: GitHub Repository
  type: GitHubRepository
  url: https://github.com/zuplo/zudoku
- group: agent
  title: ''
  type: LlmsText
  url: https://zudoku.dev/llms.txt
created: '2026-01-05'
description: Zudoku is an open-source, developer-first platform for creating clean, consistent API documentation built on a modern stack including React, TypeScript, and Vite. The tool enables developers to auto-generate documentation from OpenAPI v2/v3 schemas (supporting both single and multi-API setups) and provides built-in authentication and authorization support for OAuth2, JWT, and more.
finops:
- has_sources: false
  method: generated
  name: Zudoku Finops
  primary_unit: request
  service_category: API
  slug: zudoku-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zudoku.png
json_schemas:
- name: Zudoku API Reference
  property_count: 5
  slug: api-reference
- name: Zudoku Authentication Configuration
  property_count: 6
  slug: authentication
- name: Zudoku Plugin
  property_count: 2
  slug: plugin
- name: Zudoku Theme Configuration
  property_count: 3
  slug: theme
- name: Zudoku Configuration
  property_count: 11
  slug: zudoku-config
jsonld:
- class_count: 12
  name: Zudoku Context
  property_count: 7
  slug: zudoku-context
layout: provider
modified: '2026-05-19'
name: Zudoku
nav: Providers
network: true
overview: 'Zudoku is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Configuration API, API References API, Authentication API, and 3 more. Tagged areas include Developer Tools and Documentation.


  The Zudoku catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zudoku''s developer surface includes documentation, authentication, API reference, and 12 more developer resources.'
plans:
- name: Zudoku Plans Pricing
  plan_count: 3
  slug: zudoku-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Zudoku Rate Limits
  slug: zudoku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Zudoku — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: zudoku-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 33.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 66.9
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/zudoku/zudoku-2026-06-20T201959.png
security:
- kind: domain-security
  name: Zudoku Domain Security
  slug: zudoku-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zudoku
tags:
- Developer Tools
- Documentation
website: https://www.zudoku.dev/
---
