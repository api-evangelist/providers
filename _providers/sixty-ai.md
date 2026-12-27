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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sixty-ai/well-known/sixty-ai-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sixty-ai-my-security.txt
- group: auth
  href: https://artifacts.apis.io/sixty-ai/well-known/sixty-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sixty-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/sixty-ai/well-known/sixty-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sixty-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sixty-ai/hosts/sixty-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sixty-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sixty-ai/vendors/sixty-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sixty-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sixty.app/press/november-7-is-national-take-back-your-time-day
- group: auth
  href: https://artifacts.apis.io/sixty-ai/security/sixty-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sixty-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sixty.app
- group: start
  title: ''
  type: Login
  url: https://my.sixty.app/
- group: start
  title: ''
  type: SignUp
  url: https://my.sixty.app/sign-up
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sixty.app/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sixty.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sixty.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sixty.app/privacy
created: '2026-12-21'
description: Sixty AI is a Portland-area startup building an AI personal relationship management (PRM) assistant that highlights what needs a user's attention and manages routine work such as clearing inboxes, scheduling, drafting agendas, preparing meeting briefings, alerting on schedule changes and prompting outreach for birthdays and milestones. The company announced a seed round led by 468 Capital. Its public site at sixty.app links a web app, help center and status page; no public developer API or documentation was found.
image: https://cdn.prod.website-files.com/64f8d4f1e375ba5bb5197726/650227870f061848b86fce57_share_sixty-ai.jpg
layout: provider
modified: '2026-12-24'
name: Sixty AI
nav: Providers
network: true
overview: 'Sixty AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Productivity, Email, and Calendar.


  Sixty AI''s developer surface includes signup flow and 13 more developer resources.'
plans:
- name: Sixty AI Plans Pricing
  plan_count: 0
  slug: sixty-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Sixty AI Rate Limits
  slug: sixty-ai-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 60.7
    operational_transparency: 23.8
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
  name: Sixty AI Domain Security
  slug: sixty-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sixty-ai
tags:
- Company
- Artificial Intelligence
- Productivity
- Email
- Calendar
- Scheduling
- Personal Relationship Management
website: https://sixty.app
---
