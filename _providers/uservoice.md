---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The UserVoice Admin API v2 provides a fast and easy way of working with your feedback data, enabling you to build client applications and custom integrations for administrative operations including da
  name: UserVoice Admin API
  slug: uservoice-admin-api
- description: The UserVoice Helpdesk API exposes the core end-user and admin functionality of UserVoice, making it easy to build client applications or integrations with your own systems using OAuth 1.0a authentica
  name: UserVoice Helpdesk API
  slug: uservoice-helpdesk-api
- description: The UserVoice Idea Collection API enables developers to create custom experiences for capturing feedback from users across multiple platforms including web and mobile, using OAuth Authorization Code F
  name: UserVoice Idea Collection API
  slug: uservoice-idea-collection-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/uservoice/security/uservoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uservoice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uservoice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uservoice.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/uservoice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uservoice
- group: other
  title: ''
  type: X
  url: https://twitter.com/uservoice
- group: company
  title: ''
  type: Blog
  url: https://www.uservoice.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uservoice.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uservoice.com/
- group: commercial
  href: https://artifacts.apis.io/uservoice/plans/uservoice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uservoice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uservoice/rate-limits/uservoice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uservoice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uservoice/finops/uservoice-finops.yml
  title: ''
  type: FinOps
  url: finops/uservoice-finops.yml
created: '2026-06-13'
description: UserVoice is a product feedback and ideation platform with a REST API for managing ideas, gathering votes, tracking status updates, and syncing user feedback with product roadmaps. It provides an Admin API v2 for administrative operations, a Helpdesk API for end-user and support functionality, and an Idea Collection API for custom feedback capture experiences across web and mobile platforms.
finops:
- has_sources: false
  method: generated
  name: UserVoice Finops
  primary_unit: ''
  service_category: ''
  slug: uservoice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uservoice.png
jsonld:
- class_count: 30
  name: Uservoice Context
  property_count: 6
  slug: uservoice-context
layout: provider
modified: '2026-06-13'
name: UserVoice
nav: Providers
network: true
overview: 'UserVoice is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Admin API, and 2 more. Tagged areas include Product Feedback, Idea Management, Customer Feedback, Product Roadmap, and Voting.


  The UserVoice catalog on APIs.io includes 1 JSON-LD context.


  UserVoice''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: UserVoice Plans Pricing
  plan_count: 4
  slug: uservoice-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: UserVoice Rate Limits
  slug: uservoice-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 28.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 27.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uservoice/uservoice-2026-06-20T200702.png
security:
- kind: domain-security
  name: UserVoice Domain Security
  slug: uservoice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uservoice
tags:
- Product Feedback
- Idea Management
- Customer Feedback
- Product Roadmap
- Voting
- Feature Requests
- User Research
- Software-as-a-Service
website: https://www.uservoice.com/
---
