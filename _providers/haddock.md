---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: haddock Agentic Access
  operation_count: 2
  slug: haddock-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 2
apis:
- baseURL: https://pos-api.haddock.app
  baseurl_source: declared
  description: Articles, categories, menus and modifier groups.
  name: haddock Catalog API
  slug: haddock-catalog-api
- baseURL: https://pos-api.haddock.app
  baseurl_source: declared
  description: Orders (tickets) with their items and payments.
  name: haddock Orders API
  slug: haddock-orders-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/haddock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/haddock/agentic-access/haddock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/haddock-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/haddock/plans/haddock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haddock-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/haddock/rules/haddock-rules.yml
  title: ''
  type: Spectral
  url: rules/haddock-rules.yml
- group: design
  href: https://artifacts.apis.io/haddock/vocabulary/haddock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/haddock-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/haddock/conventions/haddock-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/haddock-conventions.yml
- group: design
  href: https://artifacts.apis.io/haddock/conventions/haddock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haddock-conventions.yml
- group: operate
  href: https://artifacts.apis.io/haddock/lifecycle/haddock-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/haddock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haddock/lifecycle/haddock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/haddock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haddock/errors/haddock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/haddock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/haddock/conformance/haddock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haddock-conformance.yml
- group: other
  href: https://artifacts.apis.io/haddock/overlays/haddock-pos-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/haddock-pos-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/haddock/hosts/haddock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haddock-hosts.yml
- group: build
  href: https://artifacts.apis.io/haddock/integrations/haddock-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/haddock-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/haddock/authentication/haddock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haddock-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://haddock.app
- group: auth
  href: https://artifacts.apis.io/haddock/security/haddock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haddock-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://haddock.app/precios
- group: company
  title: ''
  type: Blog
  url: https://haddock.app/blog
- group: operate
  title: ''
  type: Support
  url: https://haddock.app/contacto
- group: operate
  title: ''
  type: FAQ
  url: https://haddock.app/preguntas-frecuentes-haddock
- group: build
  title: ''
  type: Integrations
  url: https://haddock.app/integraciones
- group: company
  title: ''
  type: Partners
  url: https://haddock.app/partners
- group: company
  title: ''
  type: About
  url: https://haddock.app/sobre-haddock
- group: commercial
  title: ''
  type: LegalNotice
  url: https://haddock.app/aviso-legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haddock.app/politica-de-privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haddock-app
- group: start
  title: ''
  type: Login
  url: https://web.haddock.app/login
created: '2026-12-16'
description: haddock (Haddock App S.L., Barcelona, Spain; Y Combinator-backed) builds restaurant management software marketed as 'La IA para restaurantes'. Its AI digital worker, Fina, works over WhatsApp or the haddock app to place supplier orders, keep dynamic recipe costing (escandallos) and inventories, reconcile invoices, delivery notes and bank movements, claim supplier incidents, handle pre-accounting and payroll, and answer operators with their numbers; it integrates with restaurant POS systems. It publishes a Generic API for POS integrations (pos-api.haddock.app, OpenAPI documented) that lets any POS or ERP sync catalog and orders into haddock.
image: https://framerusercontent.com/images/IdTW7vZtALi5dJuA22Wd4CW9Hw4.png
layout: provider
modified: '2026-12-17'
name: haddock
nav: Providers
network: true
overview: 'haddock publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Catalog API and Orders API. Tagged areas include Company, Restaurant, Hospitality, Artificial Intelligence, and Restaurant Management.


  The haddock catalog on APIs.io includes 1 Spectral governance ruleset.


  haddock''s developer surface includes authentication, pricing, engineering blog, support, FAQ, and 23 more developer resources.'
plans:
- name: haddock Plans Pricing
  plan_count: 5
  slug: haddock-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: haddock Rate Limits
  slug: haddock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: haddock API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: haddock-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 15.1
      score: 14.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 41.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.99
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.7
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: haddock Authentication
  slug: haddock-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: haddock Domain Security
  slug: haddock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: haddock-sync-pos-catalog
  slug: haddock-sync-pos-catalog
  url: https://artifacts.apis.io/haddock/skills/haddock-sync-pos-catalog.md
- name: haddock-sync-pos-orders
  slug: haddock-sync-pos-orders
  url: https://artifacts.apis.io/haddock/skills/haddock-sync-pos-orders.md
slug: haddock
tags:
- Company
- Restaurant
- Hospitality
- Artificial Intelligence
- Restaurant Management
- Accounting
- Procurement
- Inventory
website: https://haddock.app
---
