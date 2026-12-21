---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Legacy REST API previously documented at api-explorer.khanacademy.org (now redirects). Some endpoints under https://www.khanacademy.org/api/v1/ remain accessible for content topic trees and exercise d
  name: Khan Academy API v1 (Legacy / Internal)
  slug: api-v1-legacy
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/khan-academy/security/khan-academy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khan-academy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/khan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/khan-academy
- group: company
  title: ''
  type: Website
  url: https://www.khanacademy.org/
- group: other
  title: ''
  type: Developer
  url: https://www.khanacademy.org/
- group: commercial
  href: https://artifacts.apis.io/khan-academy/plans/khan-academy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/khan-academy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/khan-academy/rate-limits/khan-academy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/khan-academy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/khan-academy/finops/khan-academy-finops.yml
  title: ''
  type: FinOps
  url: finops/khan-academy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.khanacademy.org/feed/
created: '2026-05-08'
description: Khan Academy is a non-profit providing free online educational content. The legacy Khan Academy API (v1) is deprecated/limited and the public api-explorer.khanacademy.org redirects to the main site. Some endpoints under www.khanacademy.org/api/v1/ remain in use for internal apps and historical integrations, but Khan Academy no longer maintains a publicly supported developer program.
finops:
- has_sources: true
  method: generated
  name: Khan Academy Finops
  primary_unit: ''
  service_category: Education & Training
  slug: khan-academy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/khan-academy.png
layout: provider
modified: '2026-05-08'
name: Khan Academy
nav: Providers
network: true
overview: 'Khan Academy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EdTech, E-Learning, Non-Profit, and K-12.


  Khan Academy''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Khan Academy Plans Pricing
  plan_count: 1
  slug: khan-academy-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Khan Academy Rate Limits
  slug: khan-academy-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khan-academy/khan-academy-2026-06-20T184025.png
security:
- kind: domain-security
  name: Khan Academy Domain Security
  slug: khan-academy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: khan-academy
tags:
- EdTech
- E-Learning
- Non-Profit
- K-12
website: https://www.khanacademy.org/
---
