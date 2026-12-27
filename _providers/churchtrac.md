---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/churchtrac/security/churchtrac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/churchtrac-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/churchtrac
- group: company
  title: ''
  type: Website
  url: https://www.churchtrac.com/
- group: operate
  title: ''
  type: Support
  url: https://www.churchtrac.com/support
- group: commercial
  title: ''
  type: Plans
  url: https://www.churchtrac.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.churchtrac.com/blog
created: '2026-07-03'
description: ChurchTrac is all-in-one church management software (ChMS) for small and large churches, covering people and member management, church directory, groups, attendance and check-in, event registration, worship planning and volunteer scheduling, online giving, and fund accounting/budgeting. ChurchTrac does NOT publish a public or partner developer API - there is no documented REST API, API keys, OAuth, or webhooks for building against ChurchTrac data. Its "integrations" are ChurchTrac consuming third-party services (Stripe for giving, SendGrid/Mailchimp for email, Twilio for texting, QuickBooks for accounting, Zoom); member-facing access is via the Church Connect app and embeddable online giving forms, not a programmable API surface. This entry is documented as an honest stub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/churchtrac.png
layout: provider
modified: '2026-07-03'
name: ChurchTrac
nav: Providers
network: true
overview: 'ChurchTrac is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Church Management, ChMS, Non-Profit, Membership, and Online Giving.


  ChurchTrac''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/churchtrac/churchtrac-2026-10-11T184349.png
security:
- kind: domain-security
  name: ChurchTrac Domain Security
  slug: churchtrac-domain-security
  summary_line: TLSv1.2 · DMARC
slug: churchtrac
tags:
- Church Management
- ChMS
- Non-Profit
- Membership
- Online Giving
- Church Accounting
- Attendance
website: https://www.churchtrac.com/
---
