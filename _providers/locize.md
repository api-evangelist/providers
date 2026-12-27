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
    agent_skills: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Locize REST API enables developers to programmatically manage translation namespaces, keys, languages, and versions. It supports fetching and updating translations via CDN endpoints, reporting mis
  name: Locize REST API
  slug: locize-rest-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/locize/security/locize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.locize.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.locize.com/docs/integration/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/locize
- group: company
  title: ''
  type: Blog
  url: https://www.locize.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.locize.com/pricing/
- group: other
  title: ''
  type: X
  url: https://x.com/locize
- group: commercial
  href: https://artifacts.apis.io/locize/plans/locize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/locize/rate-limits/locize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/locize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/locize/finops/locize-finops.yml
  title: ''
  type: FinOps
  url: finops/locize-finops.yml
- group: design
  href: https://artifacts.apis.io/locize/json-ld/locize-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/locize-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/locize/locize-agents
created: '2026-06-13'
description: Locize is a localization-as-a-service platform built by the creators of i18next that connects developers, product managers, and translators to deliver translation updates continuously without requiring app redeployment. The platform provides a comprehensive REST API for managing translation namespaces, keys, importing and exporting translations, and version management across multiple languages and environments. Locize supports native i18next integration along with any i18n library and workflow, and offers CLI tooling, CDN delivery, AI-assisted translation, and in-context editing for a complete developer-friendly localization lifecycle.
finops:
- has_sources: false
  method: generated
  name: Locize Finops
  primary_unit: ''
  service_category: ''
  slug: locize-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/locize.png
jsonld:
- class_count: 30
  name: Locize Context
  property_count: 0
  slug: locize-context
layout: provider
modified: '2026-06-13'
name: Locize
nav: Providers
network: true
overview: 'Locize is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Localization, Internationalization, i18n, Translation Management, and Translation.


  The Locize catalog on APIs.io includes 1 JSON-LD context.


  Locize''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Locize Plans Pricing
  plan_count: 7
  slug: locize-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Locize Rate Limits
  slug: locize-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 24.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locize/locize-2026-06-20T184640.png
security:
- kind: domain-security
  name: Locize Domain Security
  slug: locize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: locize
tags:
- Localization
- Internationalization
- i18n
- Translation Management
- Translation
- i18next
- Developer Tools
- CDN
- Software-as-a-Service
website: https://www.locize.com/
---
