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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: Notion
  type: ParentCompany
  url: https://apis.io/providers/notion/
- group: auth
  href: https://artifacts.apis.io/cron/security/cron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cron.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.notion.so/help/category/notion-calendar
- group: company
  title: ''
  type: Blog
  url: https://cron.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://cron.com/changelog
- group: operate
  href: https://artifacts.apis.io/cron/changelog/cron-changelog.yml
  title: Cron Changelog (captured)
  type: ChangeLog
  url: changelog/cron-changelog.yml
- group: start
  title: ''
  type: SignUp
  url: https://calendar.notion.so/signup
- group: start
  title: ''
  type: Login
  url: https://calendar.notion.so/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cron.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cron.com/privacy
created: '2026-07-17'
description: Cron was a next-generation calendar application for professionals and teams, backed by Initialized Capital and later acquired by Notion, where it was rebranded and relaunched as Notion Calendar. The product offered a fast, keyboard-driven desktop and mobile calendar with multi-account scheduling, time-zone handling, team availability, and deep Notion workspace integration (calendar events linked to Notion pages and databases). Cron is an end-user consumer product and does not expose a public developer API, OpenAPI definition, SDKs, or developer portal; its public surface is a marketing site, a dated changelog (retired January 2024 at the Notion Calendar rebrand), a blog, and help documentation now hosted within Notion. This profile captures Cron's public identity and domain-security posture for the API Evangelist network.
image: https://calendar.cron.com/Cron-favicon-style1-31@2x.png
layout: provider
modified: '2026-07-18'
name: Cron
nav: Providers
network: true
overview: 'Cron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Calendar, Scheduling, and Productivity.


  Cron''s developer surface includes documentation, engineering blog, changelog, signup flow, and 7 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cron/cron-2026-07-25T210742.png
security:
- kind: domain-security
  name: Cron Domain Security
  slug: cron-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cron
tags:
- Company
- Consumer
- Calendar
- Scheduling
- Productivity
- Notion
- Calendaring
website: https://cron.com/
---
