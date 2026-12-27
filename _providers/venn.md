---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Venn's tenant-facing GraphQL API, served through an Apollo Federation gateway on AWS API Gateway. Anonymous introspection returns the full contract — 1,983 types, 320 query fields, 357 mutation fields
  name: Venn Tenant GraphQL API
  slug: venn-tenant-graphql-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/venn/rate-limits/venn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/venn-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/venn/security/venn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venn.city/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://venn.city/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venn.city/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.venn.city/
- group: operate
  href: https://artifacts.apis.io/venn/changelog/venn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/venn-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.venn.city/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/venn-city
- group: build
  href: https://artifacts.apis.io/venn/packages/venn-packages.yml
  title: ''
  type: Packages
  url: packages/venn-packages.yml
- group: build
  href: https://artifacts.apis.io/venn/packages/venn-packages.yml
  title: ''
  type: SDKs
  url: packages/venn-packages.yml
- group: design
  href: https://artifacts.apis.io/venn/components/venn-components.yml
  title: ''
  type: Components
  url: components/venn-components.yml
- group: agent
  href: https://artifacts.apis.io/venn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/venn/llms/venn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venn-llms.txt
- group: commercial
  href: https://artifacts.apis.io/venn/plans/venn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/venn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/venn/data-model/venn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/venn-data-model.yml
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/venn_stock/
- group: other
  href: https://artifacts.apis.io/venn/privacy/venn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/venn-privacy-policy.yml
created: '2026-09-02'
description: Venn is a multifamily resident-experience operating system for owner-operators of rental housing. Founded in 2016 and co-headquartered in New York and Tel Aviv, it merges a resident-facing mobile app, an operator dashboard and a single data layer over the resident lifecycle — leasing, onboarding, living, renewals, maintenance, payments, community programming and an AI concierge — synced with the property management system of record (Yardi, RealPage, Entrata, AppFolio). Venn runs an unversioned Apollo Federation GraphQL API at api.venn.city with anonymous introspection enabled, 320 query fields and 357 mutation fields across 468 object types, authenticated with AWS Cognito bearer tokens. It publishes no developer portal, API reference, OpenAPI or pricing; the contract is discoverable but the data and the docs are not public.
image: https://cdn.prod.website-files.com/6914773f376e5aaadf703caa/6914773f376e5aaadf703de2_logo.svg
layout: provider
modified: '2026-09-02'
name: Venn
nav: Providers
network: true
overview: 'Venn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Management, Multifamily, Resident Experience, and PropTech.


  Venn''s developer surface includes changelog, release notes, and 16 more developer resources.'
plans:
- name: Venn Plans Pricing
  plan_count: 0
  slug: venn-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Venn Rate Limits
  slug: venn-rate-limits
scopes:
- name: Venn Scopes
  scope_count: 4
  slug: venn-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.9
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/venn/venn-2026-10-11T132818.png
security:
- kind: authentication
  name: Venn Authentication
  slug: venn-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Venn Domain Security
  slug: venn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: venn-book-shared-space
  slug: venn-book-shared-space
  url: https://artifacts.apis.io/venn/skills/venn-book-shared-space.md
- name: venn-broadcast-to-community
  slug: venn-broadcast-to-community
  url: https://artifacts.apis.io/venn/skills/venn-broadcast-to-community.md
- name: venn-list-residents
  slug: venn-list-residents
  url: https://artifacts.apis.io/venn/skills/venn-list-residents.md
slug: venn
tags:
- Real Estate
- Property Management
- Multifamily
- Resident Experience
- PropTech
- Leasing
- Community
- Payments
- GraphQL
- Mobile App
website: https://venn.city/
---
