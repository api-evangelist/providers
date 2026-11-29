---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The EPAM Systems API provides access to platform services and data for enterprise integration and automation.
  name: EPAM Systems API
  slug: epam-systems-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/epam-systems/plans/epam-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epam-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epam-systems/rate-limits/epam-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epam-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epam-systems/finops/epam-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/epam-systems-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.epam.com/services/engineering
- group: auth
  href: https://artifacts.apis.io/epam-systems/security/epam-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epam-systems-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epam-systems
- group: company
  title: ''
  type: Website
  url: https://www.epam.com
created: '2026-04-19'
description: EPAM Systems is a major US corporation and Fortune 1000 company. The EPAM Systems API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: EPAM Systems Finops
  primary_unit: ''
  service_category: IT Services / Consulting
  slug: epam-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epam-systems.png
layout: provider
modified: '2026-10-06'
name: EPAM Systems
nav: Providers
network: true
overview: 'EPAM Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Engineering and Digital Transformation.


  EPAM Systems'' developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: EPAM Systems Plans Pricing
  plan_count: 1
  slug: epam-systems-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: EPAM Systems Rate Limits
  slug: epam-systems-rate-limits
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 7.9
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
screenshot: https://apis.io/screenshots/epam-systems/epam-systems-2026-10-11T185653.png
security:
- kind: domain-security
  name: EPAM Systems Domain Security
  slug: epam-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: epam-systems
tags:
- Software Engineering
- Digital Transformation
website: https://www.epam.com
---
