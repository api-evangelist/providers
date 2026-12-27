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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The react-dom package provides DOM-specific methods for React.
  name: React DOM API
  slug: react-dom-api
- description: Core React library for building component-based user interfaces.
  name: React Core API
  slug: react-core-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/react/plans/react-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/react-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/react/rate-limits/react-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/react-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/react/finops/react-finops.yml
  title: ''
  type: FinOps
  url: finops/react-finops.yml
- group: auth
  href: https://artifacts.apis.io/react/security/react-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/react-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://react.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://react.dev/learn
- group: company
  title: ''
  type: Blog
  url: https://react.dev/blog
- group: operate
  title: ''
  type: Community
  url: https://react.dev/community
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebook/react
- group: agent
  title: ''
  type: LlmsText
  url: https://react.dev/llms.txt
created: '2024-01-15'
description: A JavaScript library for building user interfaces, maintained by Meta and the open source community.
finops:
- has_sources: false
  method: generated
  name: React Finops
  primary_unit: request
  service_category: API
  slug: react-finops
  template: true
image: https://reactjs.org/logo-og.png
layout: provider
modified: '2026-04-28'
name: React
nav: Providers
network: true
overview: 'React is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Component-Based, Frontend, JavaScript, Single Page Application, and UI Library.


  React''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: React Plans Pricing
  plan_count: 3
  slug: react-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: React Rate Limits
  slug: react-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 11.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/react/react-2026-06-20T192631.png
security:
- kind: domain-security
  name: React Domain Security
  slug: react-domain-security
  summary_line: TLSv1.3 · HSTS
slug: react
tags:
- Component-Based
- Frontend
- JavaScript
- Single Page Application
- UI Library
- Web Development
website: https://react.dev/
---
