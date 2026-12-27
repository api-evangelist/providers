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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/winreality/plans/winreality-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/winreality-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/winreality/changelog/winreality-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/winreality-changelog.yml
- group: agent
  href: https://artifacts.apis.io/winreality/well-known/winreality-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winreality-well-known.yml
- group: other
  href: https://artifacts.apis.io/winreality/hosts/winreality-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/winreality-hosts.yml
- group: other
  href: https://artifacts.apis.io/winreality/vendors/winreality-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/winreality-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://winreality.com/dashboard/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Winreality
- group: auth
  href: https://artifacts.apis.io/winreality/security/winreality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winreality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://winreality.com/
- group: company
  title: ''
  type: Blog
  url: https://winreality.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://winreality.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://winreality.com/faq/
- group: start
  title: ''
  type: GettingStarted
  url: https://winreality.com/quick-start-guide/
- group: operate
  title: ''
  type: ChangeLog
  url: https://winreality.com/changelogs/
- group: company
  title: ''
  type: Careers
  url: https://winreality.com/careers/
- group: operate
  title: ''
  type: ContactSales
  url: https://winreality.com/contact-sales/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winreality.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winreality.com/privacy-policy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/winreality
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/WINRealityVR/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/winreality/
created: '2026-12-25'
description: WIN Reality (WIN Reality, LLC, based in Austin, Texas) builds virtual reality and AI-powered baseball and softball training. Its Train VR app for Meta Quest headsets lets hitters face simulated pitching and work through training tracks, Swing AI analyzes swings, and SmartPark serves facilities and organizations. Players, parents and coaches from youth rec through college and pro use a web dashboard to build workouts and track progress. No public developer API or documentation is published on its site.
image: https://winreality.com/wp-content/uploads/2023/10/share-1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at winreality.com.
  name: WIN Reality MCP Server
  slug: mcp-adapter-default-server
modified: '2026-12-25'
name: WIN Reality
nav: Providers
network: true
overview: 'WIN Reality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Sports Technology, Baseball, and Softball.


  WIN Reality''s developer surface includes changelog, engineering blog, support, getting-started guide, YouTube channel, and 16 more developer resources.'
plans:
- name: WIN Reality Plans Pricing
  plan_count: 1
  slug: winreality-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: WIN Reality Rate Limits
  slug: winreality-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 51.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WIN Reality Domain Security
  slug: winreality-domain-security
  summary_line: TLSv1.3 · DMARC
slug: winreality
tags:
- Company
- Virtual Reality
- Sports Technology
- Baseball
- Softball
- Artificial Intelligence
- Athletic Training
website: https://winreality.com/
---
