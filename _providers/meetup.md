---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: A single-endpoint GraphQL API for accessing and managing Meetup community data including groups, events, members, tickets (RSVPs), venues, and photos. Supports querying, mutations for event creation a
  name: Meetup GraphQL API
  slug: meetup-graphql-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/meetup/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/meetup/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meetup/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.meetup.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.meetup.com/
- group: auth
  href: https://artifacts.apis.io/meetup/security/meetup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meetup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meetup/security/meetup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetup-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.meetup.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.meetup.com/hc
- group: docs
  title: ''
  type: APIUserGuide
  url: https://help.meetup.com/hc/en-us/sections/41453323105549
- group: commercial
  title: ''
  type: Terms
  url: https://www.meetup.com/terms/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.meetup.com/privacy/
- group: build
  title: ''
  type: OAuthClients
  url: https://www.meetup.com/api/oauth/list/
- group: commercial
  href: https://artifacts.apis.io/meetup/terms/meetup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meetup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meetup/privacy/meetup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meetup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meetup/eligibility/meetup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meetup-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/meetup/data-license/meetup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meetup-data-license.yml
created: '2026-06-13'
description: Meetup is a community event platform that connects people with shared interests through in-person and online group meetings. Its GraphQL API enables developers to access group events, members, RSVPs, venue information, and community activity data. The API is available as part of the Meetup Pro subscription and supports event creation, publishing workflows, RSVP management, photo uploads, and network-wide group and event search for Pro organizers.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: The Meetup GraphQL API is a single-endpoint API that provides access to Meetup's community platform data, including groups, events, members, RSVPs, venues, photos, and Pro network management. It is av
  name: Meetup GraphQL API
  slug: meetup-graphql
image: https://www.meetup.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.meetup.com over HTTP.
  name: Meetup MCP Server
  slug: meetup
modified: '2026-10-06'
name: Meetup
nav: Providers
network: true
overview: 'Meetup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Community, Group, Meetups, and Social.


  Meetup''s developer surface includes engineering blog, terms of service, privacy policy, and 14 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 6
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 29.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 26.2
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 30.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meetup/meetup-2026-06-20T185133.png
security:
- kind: domain-security
  name: Meetup Domain Security
  slug: meetup-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meetup Vulnerability Disclosure
  slug: meetup-vulnerability-disclosure
  summary_line: no policy recorded
slug: meetup
tags:
- Event
- Community
- Group
- Meetups
- Social
- GraphQL
website: https://www.meetup.com/
---
