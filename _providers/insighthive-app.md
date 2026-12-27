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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only Watchlist API providing competitor posts, captions, images and engagement metrics.
  name: Watchlist API
  slug: watchlist
- baseURL: /api/v1
  baseurl_source: declared
  description: Read-only access to the authenticated user's competitor Watchlist.
  name: Insight Hive Watchlist API API
  slug: insight-hive-watchlist-api-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/insighthive-app/plans/insighthive-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insighthive-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/insighthive-app/rules/insighthive-app-rules.yml
  title: ''
  type: Spectral
  url: rules/insighthive-app-rules.yml
- group: design
  href: https://artifacts.apis.io/insighthive-app/json-ld/insighthive-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insighthive-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/insighthive-app/vocabulary/insighthive-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insighthive-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/insighthive-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/insighthive-app/data-model/insighthive-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insighthive-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/insighthive-app/security/insighthive-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insighthive-app-domain-security.yml
- group: design
  href: https://artifacts.apis.io/insighthive-app/errors/insighthive-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insighthive-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insighthive-app/conformance/insighthive-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insighthive-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/insighthive-app/hosts/insighthive-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insighthive-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/insighthive-app/vendors/insighthive-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insighthive-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://insighthive.app/login
- group: company
  title: ''
  type: Website
  url: https://insighthive.app
- group: docs
  title: ''
  type: Documentation
  url: https://insighthive.app/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://insighthive.app/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://insighthive.app/docs/api/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://insighthive.app/register
- group: operate
  title: ''
  type: Support
  url: https://insighthive.app/contact
- group: company
  title: ''
  type: Blog
  url: https://insighthive.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://insighthive.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insighthive.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insighthive.app/privacy-policy
created: '2026-11-13'
description: Insight Hive provides a social media scheduling and competitor analysis platform for publishers, offering tools such as post scheduling, competitor post monitoring, and various free utilities. The service includes a read‑only Watchlist API that returns competitor posts with captions, images, and engagement metrics. It operates under a freemium model with Basic and Pro tiers, requiring API tokens for access. The company emphasizes privacy, terms of service, and offers resources like pricing, refund policy, and affiliate programs.
json_schemas:
- name: CompetitorPage
  property_count: 6
  slug: insighthive-app-competitor-page
- name: CompetitorPost
  property_count: 11
  slug: insighthive-app-competitor-post
- name: PaginationMeta
  property_count: 4
  slug: insighthive-app-pagination-meta
jsonld:
- class_count: 3
  name: Insighthive App Context
  property_count: 20
  slug: insighthive-app-context
layout: provider
modified: '2026-11-13'
name: Insight Hive
nav: Providers
network: true
overview: 'Insight Hive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Watchlist API API, and 1 more. Tagged areas include Social Media, Scheduling, Competitor Analysis, and Software-as-a-Service.


  The Insight Hive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Insight Hive''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Insight Hive Plans Pricing
  plan_count: 3
  slug: insighthive-app-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Insight Hive API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: insighthive-app-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 44.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 50.5
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/insighthive-app/insighthive-app-2026-12-08T220728.png
security:
- kind: domain-security
  name: Insight Hive Domain Security
  slug: insighthive-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insighthive-app
tags:
- Social Media
- Scheduling
- Competitor Analysis
- Software-as-a-Service
website: https://insighthive.app
---
