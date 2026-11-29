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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Kreya is a GUI client for gRPC and REST APIs with innovative features for environments, authorizations, and more.
  name: Kreya
  slug: kreya
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kreya/plans/kreya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kreya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kreya/rate-limits/kreya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kreya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kreya/finops/kreya-finops.yml
  title: ''
  type: FinOps
  url: finops/kreya-finops.yml
- group: auth
  href: https://artifacts.apis.io/kreya/security/kreya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kreya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kreya.app/
- group: docs
  title: ''
  type: Documentation
  url: https://kreya.app/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riok/Kreya
- group: company
  title: ''
  type: Blog
  url: https://kreya.app/blog/
- group: agent
  title: ''
  type: LlmsText
  url: https://kreya.app/llms.txt
created: '2026-03-16'
description: Kreya is a GUI client for gRPC, REST, GraphQL, WebSocket, and Server-Sent Events APIs. All data is stored in git-diffable files for easy reviews and versioning. Kreya provides automated snapshot and scripted tests, flexible environments, and support for all gRPC streaming modes.
finops:
- has_sources: false
  method: generated
  name: Kreya Finops
  primary_unit: request
  service_category: API
  slug: kreya-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kreya.png
layout: provider
modified: '2026-04-28'
name: Kreya
nav: Providers
network: true
overview: 'Kreya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, Developer Tools, gRPC, and REST.


  Kreya''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Kreya Plans Pricing
  plan_count: 3
  slug: kreya-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Kreya Rate Limits
  slug: kreya-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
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
    developer_ergonomics: 14.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kreya/kreya-2026-06-20T184156.png
security:
- kind: domain-security
  name: Kreya Domain Security
  slug: kreya-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kreya
tags:
- API Client
- Developer Tools
- gRPC
- REST
website: https://kreya.app/
---
