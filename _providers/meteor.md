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
    agent_skills: verified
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Meteor is an open-source JavaScript platform providing a full-stack development environment with real-time data synchronization, server-side rendering, and a package ecosystem (Atmosphere).
  name: Meteor
  slug: meteor
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/meteor/plans/meteor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meteor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meteor/rate-limits/meteor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meteor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meteor/finops/meteor-finops.yml
  title: ''
  type: FinOps
  url: finops/meteor-finops.yml
- group: auth
  href: https://artifacts.apis.io/meteor/security/meteor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meteor-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meteor-software
- group: company
  title: ''
  type: Website
  url: https://www.meteor.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meteor
- group: operate
  title: ''
  type: Community
  url: https://forums.meteor.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.meteor.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://forums.meteor.com/latest.rss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meteor/agent-skills
created: '2025-02-17'
description: Meteor is a full-stack JavaScript platform for building modern web and mobile applications. It provides documentation, resources, and API references to help developers build and deploy applications with real-time capabilities.
finops:
- has_sources: false
  method: generated
  name: Meteor Finops
  primary_unit: request
  service_category: API
  slug: meteor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meteor.png
layout: provider
modified: '2026-05-29'
name: Meteor
nav: Providers
network: true
overview: 'Meteor is listed with 1 API on the [APIs.io](https://apis.io/) network: Meteor. Tagged areas include Full-Stack, JavaScript, Mobile Development, Real-Time, and Web Development.


  Meteor''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Meteor Plans Pricing
  plan_count: 3
  slug: meteor-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Meteor Rate Limits
  slug: meteor-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 24.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 32.9
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meteor/meteor-2026-06-20T185254.png
security:
- kind: domain-security
  name: Meteor Domain Security
  slug: meteor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: meteor
tags:
- Full-Stack
- JavaScript
- Mobile Development
- Real-Time
- Web Development
website: https://www.meteor.com/
---
