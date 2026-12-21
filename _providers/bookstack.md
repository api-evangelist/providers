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
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: The BookStack REST API provides programmatic access to manage the full content hierarchy of a BookStack instance including books, chapters, pages, shelves, attachments, image galleries, comments, role
  name: BookStack REST API
  slug: bookstack-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/bookstack/security/bookstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bookstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bookstack/security/bookstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bookstackapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bookstackapp.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://codeberg.org/bookstack/bookstack
- group: company
  title: ''
  type: Blog
  url: https://www.bookstackapp.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bookstackapp.com/blog/index.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bookstackapp.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.bookstackapp.com/
- group: other
  title: ''
  type: X
  url: https://fosstodon.org/@bookstack
- group: commercial
  href: https://artifacts.apis.io/bookstack/plans/bookstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bookstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bookstack/rate-limits/bookstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bookstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bookstack/finops/bookstack-finops.yml
  title: ''
  type: FinOps
  url: finops/bookstack-finops.yml
created: 2026-06-13
description: BookStack is a free, open-source, self-hosted wiki and documentation platform built with PHP and Laravel. It provides a REST API for managing the full content hierarchy including books, chapters, pages, and shelves, as well as attachments, image galleries, comments, roles, users, audit logs, imports, search, tags, and content permissions across hierarchical knowledge bases.
finops:
- has_sources: false
  method: generated
  name: BookStack Finops
  primary_unit: ''
  service_category: ''
  slug: bookstack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bookstack.png
layout: provider
modified: '2026-06-13'
name: BookStack
nav: Providers
network: true
overview: 'BookStack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wiki, Documentation, Knowledge Base, Self-Hosted, and Open Source.


  BookStack''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: BookStack Plans Pricing
  plan_count: 1
  slug: bookstack-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: BookStack Rate Limits
  slug: bookstack-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bookstack/bookstack-2026-06-20T173603.png
security:
- kind: domain-security
  name: BookStack Domain Security
  slug: bookstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BookStack Vulnerability Disclosure
  slug: bookstack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bookstack
tags:
- Wiki
- Documentation
- Knowledge Base
- Self-Hosted
- Open Source
- Content Management
website: https://www.bookstackapp.com/
---
