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
- description: Full-featured REST API for the Taiga agile project management platform, providing programmatic access to projects, milestones, epics, user stories, tasks, issues, wiki pages, webhooks, timelines, user
  name: Taiga REST API
  slug: taiga-rest-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/taiga/security/taiga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taiga-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taiga/security/taiga-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taiga-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taiga/security/taiga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taiga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taiga.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taiga.io/api.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/taigaio/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taigaio
- group: company
  title: ''
  type: Blog
  url: https://blog.taiga.io
- group: commercial
  title: ''
  type: Pricing
  url: https://taiga.io/deployment-pricing-options/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taiga.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/taigaio
- group: commercial
  href: https://artifacts.apis.io/taiga/plans/taiga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taiga-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taiga/rate-limits/taiga-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taiga-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taiga/finops/taiga-finops.yml
  title: ''
  type: FinOps
  url: finops/taiga-finops.yml
- group: other
  href: https://artifacts.apis.io/taiga/compliance/taiga-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taiga-compliance.yml
created: '2026-06-13'
description: Taiga is an open-source agile project management platform with a comprehensive REST API for managing projects, sprints, user stories, issues, tasks, epics, wiki pages, webhooks, and team member assignments. The API supports both standard bearer token and application token authentication, with optional server-side throttling. Available as a cloud-hosted service or self-hosted deployment.
finops:
- has_sources: false
  method: generated
  name: Taiga Finops
  primary_unit: ''
  service_category: ''
  slug: taiga-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taiga.png
layout: provider
modified: '2026-06-13'
name: Taiga
nav: Providers
network: true
overview: 'Taiga is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agile, Project Management, Scrum, Kanban, and Issue Tracking.


  Taiga''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Taiga Plans Pricing
  plan_count: 6
  slug: taiga-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Taiga Rate Limits
  slug: taiga-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 17.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taiga/taiga-2026-06-20T194855.png
security:
- kind: domain-security
  name: Taiga Domain Security
  slug: taiga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taiga Vulnerability Disclosure
  slug: taiga-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Taiga Trust Center
  slug: taiga-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: taiga
tags:
- Agile
- Project Management
- Scrum
- Kanban
- Issue Tracking
- Open Source
- Sprints
- User Stories
- Epic
- Task
website: https://taiga.io
---
