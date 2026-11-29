---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: REST API for managing products, variants, offer codes, custom fields, sales, subscribers, license keys, resource subscriptions (webhooks), and the authenticated user account on Gumroad. Authentication
  name: Gumroad v2 API
  slug: v2-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://gumroad.com/blog
- group: auth
  href: https://artifacts.apis.io/gumroad/security/gumroad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gumroad-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gumroad
- group: company
  title: ''
  type: Website
  url: https://gumroad.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.gumroad.com/api
- group: operate
  title: ''
  type: Help Center
  url: https://gumroad.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://gumroad.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://gumroad.com/signup
- group: other
  title: ''
  type: Discover
  url: https://gumroad.com/discover
- group: operate
  title: ''
  type: Support
  url: https://gumroad.com/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gumroad
created: '2026-05-11'
description: Gumroad is a digital commerce platform that lets creators sell e-books, courses, software, memberships, music, and physical goods directly to their audience without needing a storefront, with built-in checkout, licensing, affiliate management, and analytics. The Gumroad v2 REST API provides programmatic access to products, sales, subscribers, offer codes, license keys, customers, and the authenticated user account. Authentication uses OAuth 2.0 access tokens passed in the Authorization header.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gumroad.png
layout: provider
modified: '2026-10-06'
name: Gumroad
nav: Providers
network: true
overview: 'Gumroad is listed with 1 API on the [APIs.io](https://apis.io/) network: v2 API. Tagged areas include Digital Commerce, Creator Economy, Digital Products, Membership, and License Keys.


  Gumroad''s developer surface includes engineering blog, documentation, pricing, signup flow, support, and 6 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 16.7
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 20.0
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
screenshot: https://apis.io/screenshots/gumroad/gumroad-2026-06-20T182434.png
security:
- kind: domain-security
  name: Gumroad Domain Security
  slug: gumroad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gumroad
tags:
- Digital Commerce
- Creator Economy
- Digital Products
- Membership
- License Keys
- Affiliates
- E-Commerce
website: https://gumroad.com
---
