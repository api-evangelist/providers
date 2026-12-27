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
api_count: 2
apis:
- description: 'Auto-generated GraphQL API providing schema-based access to Craft CMS content including entries, assets, categories, tags, and custom fields. Access is controlled via bearer token authentication tied '
  name: Craft CMS GraphQL API
  slug: graphql-api
- description: Official Craft CMS plugin that creates configurable JSON REST endpoints for any element type (entries, assets, categories, users). Endpoints are defined via a PHP configuration file mapping URL patter
  name: Craft CMS Element API
  slug: element-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/craft-cms/security/craft-cms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/craft-cms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/craft-cms/security/craft-cms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craft-cms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craftcms.com
- group: docs
  title: ''
  type: Documentation
  url: https://craftcms.com/docs/5.x/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/craftcms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/craftcms
- group: other
  title: ''
  type: X
  url: https://twitter.com/craftcms
- group: company
  title: ''
  type: Blog
  url: https://craftcms.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://craftcms.com/blog.rss
- group: commercial
  title: ''
  type: Pricing
  url: https://craftcms.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.craftcms.com/
- group: commercial
  href: https://artifacts.apis.io/craft-cms/plans/craft-cms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craft-cms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/craft-cms/rate-limits/craft-cms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craft-cms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craft-cms/finops/craft-cms-finops.yml
  title: ''
  type: FinOps
  url: finops/craft-cms-finops.yml
- group: design
  href: https://artifacts.apis.io/craft-cms/json-ld/craft-cms-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/craft-cms-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/craftcms/skills
created: '2026-06-12'
description: Craft CMS is a flexible, self-hosted PHP content management system built on Yii 2, designed for creating bespoke digital experiences. It features an auto-generated GraphQL API for headless implementations, enabling queries against entries, assets, categories, and custom fields via token-based authentication. The Element API plugin extends Craft with configurable JSON REST endpoints for any element type, using URL pattern routing and the Fractal transformation library. Craft supports multi-site architecture, unlimited content types, and is deployable on-premise or via Craft Cloud, the official managed hosting platform.
finops:
- has_sources: true
  method: generated
  name: Craft CMS Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: craft-cms-finops
  template: false
graphqls:
- description: 'Craft CMS includes a built-in, auto-generated GraphQL API available since version 3.3. The schema exposes all content elements — entries, assets, categories, tags, global sets, users, and addresses — '
  name: Craft CMS GraphQL API
  slug: craft-cms-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/craft-cms.png
jsonld:
- class_count: 24
  name: Craft Cms Context
  property_count: 0
  slug: craft-cms-context
layout: provider
modified: '2026-06-12'
name: Craft CMS
nav: Providers
network: true
overview: 'Craft CMS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Content Management, GraphQL, REST, and Headless.


  The Craft CMS catalog on APIs.io includes 1 JSON-LD context.


  Craft CMS''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Craft CMS Plans Pricing
  plan_count: 4
  slug: craft-cms-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Craft CMS Rate Limits
  slug: craft-cms-rate-limits
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 29.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 48.8
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 30.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/craft-cms/craft-cms-2026-06-20T175204.png
security:
- kind: domain-security
  name: Craft CMS Domain Security
  slug: craft-cms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Craft CMS Vulnerability Disclosure
  slug: craft-cms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: craft-cms
tags:
- CMS
- Content Management
- GraphQL
- REST
- Headless
- PHP
- Headless CMS
website: https://craftcms.com
---
