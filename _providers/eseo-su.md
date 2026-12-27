---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ESEO Agentic Access
  operation_count: 3
  slug: eseo-su-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://eseo.su/api/v1
  baseurl_source: declared
  description: AI-генератор SEO-карточек для Wildberries, Ozon и Яндекс.Маркет
  name: ESEO Public API
  slug: eseo-public-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/eseo-su/agentic-access/eseo-su-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eseo-su-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/eseo-su/plans/eseo-su-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eseo-su-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eseo-su/rules/eseo-su-rules.yml
  title: ''
  type: Spectral
  url: rules/eseo-su-rules.yml
- group: design
  href: https://artifacts.apis.io/eseo-su/json-ld/eseo-su-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eseo-su-context.jsonld
- group: design
  href: https://artifacts.apis.io/eseo-su/vocabulary/eseo-su-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eseo-su-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eseo-su/data-model/eseo-su-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eseo-su-data-model.yml
- group: operate
  href: https://artifacts.apis.io/eseo-su/changelog/eseo-su-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eseo-su-changelog.yml
- group: design
  href: https://artifacts.apis.io/eseo-su/errors/eseo-su-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eseo-su-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eseo-su/conformance/eseo-su-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eseo-su-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eseo-su/llms/eseo-su-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eseo-su-llms.txt
- group: other
  href: https://artifacts.apis.io/eseo-su/hosts/eseo-su-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eseo-su-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://eseo.su/help
- group: operate
  title: ''
  type: StatusPage
  url: https://eseo.su/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eseo.su/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://eseo.su/pricing
- group: start
  title: ''
  type: Login
  url: https://eseo.su/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://eseo.su/changelog
- group: company
  title: ''
  type: Blog
  url: https://eseo.su/blog
- group: docs
  title: ''
  type: APIReference
  url: https://eseo.su/developers
- group: auth
  href: https://artifacts.apis.io/eseo-su/authentication/eseo-su-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eseo-su-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eseo-su/security/eseo-su-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eseo-su-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eseo.su/
created: '2026-11-07'
description: ESEO is an AI-powered service that generates complete product cards for Russian e‑commerce marketplaces such as Wildberries, Ozon and Yandex Market. It creates SEO‑optimized text, infographics, photos and videos, offering two variants and competitor analysis to help sellers improve listings and increase sales.
image: https://eseo.su/api/og
jsonld:
- class_count: 3
  name: Eseo Su Context
  property_count: 10
  slug: eseo-su-context
layout: provider
modified: '2026-11-07'
name: ESEO
nav: Providers
network: true
overview: 'ESEO is listed with 1 API on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Artificial Intelligence, E-Commerce, SEO, Marketplace, and Automation.


  The ESEO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ESEO''s developer surface includes changelog, support, pricing, engineering blog, API reference, authentication, and 16 more developer resources.'
plans:
- name: ESEO Plans Pricing
  plan_count: 4
  slug: eseo-su-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ESEO API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: eseo-su-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    base: 44.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 52.3
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: ESEO Authentication
  slug: eseo-su-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ESEO Domain Security
  slug: eseo-su-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eseo-su
tags:
- Artificial Intelligence
- E-Commerce
- SEO
- Marketplace
- Automation
- Company
website: https://eseo.su/
---
