---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The KeystoneJS 5 headless-CMS GraphQL backend that serves the provivi.com marketing site. It exposes 199 types, 83 query fields and 122 mutation fields covering the site's content model — Article, Pre
  name: Provivi Content GraphQL API
  slug: provivi-content-graphql-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/provivi/security/provivi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provivi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.provivi.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.provivi.com/en/news-articles
- group: operate
  title: ''
  type: PressReleases
  url: https://www.provivi.com/en/press-release
- group: operate
  title: ''
  type: Support
  url: https://www.provivi.com/en/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.provivi.com/en/frequently-asked-questions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.provivi.com/en/terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.provivi.com/en/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.provivi.com/en/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/provivi-inc-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Provivitm
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCyb-kB-BI_xMpXO3bzmjrBA
- group: docs
  href: https://artifacts.apis.io/provivi/graphql/provivi-content-schema.graphql
  title: ''
  type: GraphQL
  url: graphql/provivi-content-schema.graphql
- group: auth
  href: https://artifacts.apis.io/provivi/authentication/provivi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/provivi-authentication.yml
- group: design
  href: https://artifacts.apis.io/provivi/conventions/provivi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/provivi-conventions.yml
- group: design
  href: https://artifacts.apis.io/provivi/data-model/provivi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/provivi-data-model.yml
- group: design
  href: https://artifacts.apis.io/provivi/errors/provivi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/provivi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/provivi/conformance/provivi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/provivi-conformance.yml
- group: design
  href: https://artifacts.apis.io/provivi/lifecycle/provivi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/provivi-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/provivi/plans/provivi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/provivi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/provivi/rate-limits/provivi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/provivi-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/provivi/llms/provivi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/provivi-llms.txt
- group: build
  href: https://artifacts.apis.io/provivi/packages/provivi-packages.yml
  title: ''
  type: Packages
  url: packages/provivi-packages.yml
created: '2026-08-26'
description: 'Provivi, Inc. is an agricultural biotechnology company headquartered at 1701 Colorado Avenue, Santa Monica, California, founded in 2013 by Pedro Coelho, Peter Meinhold and Nobel laureate Frances Arnold. Provivi manufactures insect sex pheromones using a patented catalytic olefin-metathesis process that cuts production cost far enough to make mating-disruption pest control economic on high-acreage row crops — corn, rice and soy — rather than only on high-value specialty crops. Its commercial products target fall armyworm (Spodoptera frugiperda) and are distributed through regional partners including UPL in Mexico, Koppert in Brazil, AgNova in Australia, Andermatt in East Africa and Susbin in Argentina. Provivi is not a software vendor: it runs no developer program, publishes no API documentation, terms of use or pricing for machine access, and ships no SDKs. The only machine-readable surface it operates is the undocumented KeystoneJS GraphQL backend that serves content to provivi.com.'
graphqls:
- description: This is the KeystoneJS 5 headless-CMS backend that serves the `provivi.com` marketing site. It is the
  name: Provivi Content GraphQL API
  slug: provivi-graphql
image: https://www.provivi.com/assets/favicon.png
layout: provider
modified: '2026-08-26'
name: Provivi
nav: Providers
network: true
overview: 'Provivi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Biotechnology, Crop Protection, and Pheromones.


  Provivi''s developer surface includes engineering blog, support, FAQ, YouTube channel, authentication, and 18 more developer resources.'
plans:
- name: Provivi Plans Pricing
  plan_count: 0
  slug: provivi-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Provivi Rate Limits
  slug: provivi-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/provivi/provivi-2026-09-02T152245.png
security:
- kind: authentication
  name: Provivi Authentication
  slug: provivi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Provivi Domain Security
  slug: provivi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: provivi
tags:
- Agriculture
- AgTech
- Biotechnology
- Crop Protection
- Pheromones
- Sustainability
- Content Management
- GraphQL
website: https://www.provivi.com/en
---
