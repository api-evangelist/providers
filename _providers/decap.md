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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Decap CMS communicates with Git hosting providers (GitHub, GitLab, Bitbucket, Azure, Gitea) through their REST and GraphQL APIs to read, create, update, and delete content entries, manage media file u
  name: Decap CMS Git Backend API
  slug: decap-cms-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/decap/security/decap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decapcms.org/
- group: docs
  title: ''
  type: Documentation
  url: https://decapcms.org/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/decaporg
- group: company
  title: ''
  type: Blog
  url: https://decapcms.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://decapcms.org/turbo/
- group: other
  title: ''
  type: X
  url: https://x.com/Decap_CMS
- group: commercial
  href: https://artifacts.apis.io/decap/plans/decap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/decap/rate-limits/decap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/decap/finops/decap-finops.yml
  title: ''
  type: FinOps
  url: finops/decap-finops.yml
created: '2026-06-13'
description: Decap CMS (formerly Netlify CMS) is an open-source, Git-based headless content management system for static site generators and modern frontend frameworks. It provides a web-based editorial UI for managing content stored directly in Git repositories, supporting collections of entries and media files, rich-text editing, editorial workflows (draft/review/publish), and i18n. Content operations are proxied to Git hosting backends (GitHub, GitLab, Bitbucket, Azure, Gitea) via their respective REST and GraphQL APIs. Decap Turbo adds a managed cloud layer with a database proxy, centralized authentication, user roles, real-time collaboration presence, and priority support.
finops:
- has_sources: false
  method: generated
  name: Decap CMS Finops
  primary_unit: ''
  service_category: ''
  slug: decap-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/decap.png
layout: provider
modified: '2026-06-13'
name: Decap CMS
nav: Providers
network: true
overview: 'Decap CMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Headless CMS, Git-based CMS, Content Management, and Static Site Generator.


  Decap CMS''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: Decap CMS Plans Pricing
  plan_count: 4
  slug: decap-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Decap CMS Rate Limits
  slug: decap-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/decap/decap-2026-06-20T175749.png
security:
- kind: domain-security
  name: Decap CMS Domain Security
  slug: decap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: decap
tags:
- CMS
- Headless CMS
- Git-based CMS
- Content Management
- Static Site Generator
- JAMstack
- Open Source
- Editorial Workflow
website: https://decapcms.org/
---
