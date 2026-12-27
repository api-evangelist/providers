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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/weconvene/integrations/weconvene-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/weconvene-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/weconvene/well-known/weconvene-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weconvene-well-known.yml
- group: other
  href: https://artifacts.apis.io/weconvene/hosts/weconvene-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weconvene-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.weconvene.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://developer.weconvene.com/
- group: auth
  href: https://artifacts.apis.io/weconvene/security/weconvene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weconvene-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weconvene.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.weconvene.com/signup/
- group: operate
  title: ''
  type: Support
  url: https://www.weconvene.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.weconvene.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weconvene.com/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weconvene.com/legal/#privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weconvene/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/weconvene
created: '2026-12-24'
description: 'WeConvene (WeConvene Group, headquartered at 99 Wall Street, New York) is a cloud-based event-management platform for the capital markets community. It helps sell-side firms, investor relations teams and buy-side investors create, distribute, market and execute professional meetings, including virtual ones, under its "book better" banner: organizing investor access programs, tracking meeting bookings and measuring performance in one place. The public website does not document a developer API.'
image: https://assets.weconvene.com/homepage/v9.5/og.png
layout: provider
modified: '2026-12-24'
name: WeConvene
nav: Providers
network: true
overview: 'WeConvene is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Capital Markets, Event Management, Investor Relations, and Meetings.


  WeConvene''s developer surface includes documentation, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WeConvene Domain Security
  slug: weconvene-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weconvene
tags:
- Company
- Capital Markets
- Event Management
- Investor Relations
- Meetings
- Scheduling
- Financial Services
website: https://www.weconvene.com/
---
