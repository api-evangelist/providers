---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Members-only REST API for the Recurse Center community: Recurser profiles and profile search (filtered by scope, role, offset and limit), and the list of RC batches. Authenticated with OAuth 2.0 autho'
  name: Recurse Center API
  slug: recurse-center-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/recurse-center/plans/recurse-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recurse-center-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/recurse-center/authentication/recurse-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recurse-center-authentication.yml
- group: other
  href: https://artifacts.apis.io/recurse-center/hosts/recurse-center-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recurse-center-hosts.yml
- group: auth
  href: https://artifacts.apis.io/recurse-center/security/recurse-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recurse-center-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.recurse.com
- group: company
  title: ''
  type: Blog
  url: https://www.recurse.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.recurse.com/blog.rss
- group: start
  title: ''
  type: Login
  url: https://www.recurse.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recursecenter
- group: operate
  title: ''
  type: FAQ
  url: https://www.recurse.com/faq
- group: company
  title: ''
  type: About
  url: https://www.recurse.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/recurse-center/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RecurseCenter
- group: other
  title: ''
  type: X
  url: https://x.com/recursecenter
coverage:
  checked: '2026-12-23'
  detail: The Recurse Center API at www.recurse.com/api/v1 answers anonymous requests with a JSON not_found and its reference, the private recursecenter/wiki GitHub wiki cited in RC's own client code, returns 404 to outsiders, so it is usable only by people who have attended RC.
  evidence:
  - status: 404
    url: https://www.recurse.com/api/v1/batches
  - status: 404
    url: https://github.com/recursecenter/wiki/wiki/Recurse-Center-API
  - status: 200
    url: https://www.recurse.com/
  reason: auth-required
  state: gated
created: '2026-12-23'
description: The Recurse Center (RC) is a self-directed, community-driven educational retreat for programmers in New York City and online, funded by a built-in recruiting agency so the retreat is free to attend. RC runs a members-only Recurse Center API at www.recurse.com/api/v1 (profiles, profile search and batches) secured with OAuth 2.0 or personal access tokens, which its own open-source community apps such as pairing-bot, RSVPBot and blaggregator consume; its reference documentation is not public.
image: https://d29xw0ra2h4o4u.cloudfront.net/assets/logo_opengraph-d6bd877dfe11aacac78e8fe83038008b6bb2917578a044d43d27b0b1a57e1bf8.png
layout: provider
modified: '2026-12-23'
name: Recurse Center
nav: Providers
network: true
overview: 'Recurse Center is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Programming, Community, and Recruiting.


  Recurse Center''s developer surface includes authentication, engineering blog, FAQ, YouTube channel, and 10 more developer resources.'
plans:
- name: Recurse Center Plans Pricing
  plan_count: 1
  slug: recurse-center-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Recurse Center Rate Limits
  slug: recurse-center-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 15.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Recurse Center Authentication
  slug: recurse-center-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Recurse Center Domain Security
  slug: recurse-center-domain-security
  summary_line: TLSv1.3 · HSTS
slug: recurse-center
tags:
- Company
- Education
- Programming
- Community
- Recruiting
- OAuth
- New York City
website: https://www.recurse.com
---
