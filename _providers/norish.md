---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The HTTP API each Norish instance serves under /api/v1, covering a public health check plus authenticated recipe read/search/create/import, grocery list management, stores, and planned recipes for tod
  name: Norish Recipe API
  slug: norish-recipe-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/norish/security/norish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://norish.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.norish.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.norish.dev/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/norish-recipes
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/norish-recipes/norish
- group: operate
  title: ''
  type: Support
  url: https://github.com/norish-recipes/norish/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/norish-recipes/norish/blob/main/LICENSE
- group: build
  href: https://artifacts.apis.io/norish/packages/norish-packages.yml
  title: ''
  type: Packages
  url: packages/norish-packages.yml
- group: design
  href: https://artifacts.apis.io/norish/lifecycle/norish-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/norish-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/norish/changelog/norish-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/norish-changelog.yml
- group: design
  href: https://artifacts.apis.io/norish/conformance/norish-conformance.yml
  title: ''
  type: Conformance
  url: conformance/norish-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/norish/plans/norish-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/norish-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/norish/llms/norish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/norish-llms.txt
- group: agent
  href: https://artifacts.apis.io/norish/mcp/norish-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/norish-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.norish.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.norish.dev/reference/api
- group: auth
  href: https://artifacts.apis.io/norish/authentication/norish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/norish-authentication.yml
- group: design
  href: https://artifacts.apis.io/norish/conventions/norish-conventions.yml
  title: ''
  type: Conventions
  url: conventions/norish-conventions.yml
- group: design
  href: https://artifacts.apis.io/norish/conventions/norish-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/norish-conventions.yml
- group: operate
  href: https://artifacts.apis.io/norish/rate-limits/norish-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/norish-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/norish/data-model/norish-data-model.yml
  title: ''
  type: DataModel
  url: data-model/norish-data-model.yml
- group: agent
  href: https://artifacts.apis.io/norish/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/norish/terms/norish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/norish-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/norish/data-license/norish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/norish-data-license.yml
created: '2026-08-27'
description: Norish is an open-source, self-hosted recipe and meal-planning application built for households — import a recipe from a URL, video or photo, plan the week on a shared calendar, and keep a grocery list that every member of the household sees update in real time. It is distributed as a Docker image (norishapp/norish) under AGPL-3.0 and runs entirely on the operator's own hardware, with PostgreSQL, Redis and a Python parser service behind it. Each instance exposes an HTTP API under /api/v1 — recipes, recipe imports, groceries, stores and planned recipes — secured with an instance-issued API key, plus a generated OpenAPI document and a Scalar API reference that are served from the running instance to signed-in users.
image: https://raw.githubusercontent.com/norish-recipes/norish/main/.github/assets/logo.svg
layout: provider
modified: '2026-08-27'
name: Norish
nav: Providers
network: true
overview: 'Norish is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recipes, Meal Planning, Groceries, and Food.


  Norish''s developer surface includes documentation, getting-started guide, support, changelog, API reference, authentication, and 19 more developer resources.'
plans:
- name: Norish Plans Pricing
  plan_count: 0
  slug: norish-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Norish Rate Limits
  slug: norish-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: base
      contribution: 2.49
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 25.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 50.0
  previous_composite: 26.9
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/norish/norish-2026-09-02T150800.png
security:
- kind: authentication
  name: Norish Authentication
  slug: norish-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Norish Domain Security
  slug: norish-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: norish-import-a-recipe
  slug: norish-import-a-recipe
  url: https://artifacts.apis.io/norish/skills/norish-import-a-recipe.md
- name: norish-plan-the-week
  slug: norish-plan-the-week
  url: https://artifacts.apis.io/norish/skills/norish-plan-the-week.md
- name: norish-stock-the-grocery-list
  slug: norish-stock-the-grocery-list
  url: https://artifacts.apis.io/norish/skills/norish-stock-the-grocery-list.md
slug: norish
tags:
- Company
- Recipes
- Meal Planning
- Groceries
- Food
- Self-Hosted
- Open Source
- Household
- Calendar
- CalDAV
website: https://norish.dev
---
