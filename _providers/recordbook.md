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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://recordbook.io/security
- group: commercial
  href: https://artifacts.apis.io/recordbook/plans/recordbook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recordbook-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/recordbook/security/recordbook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recordbook-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/recordbook/llms/recordbook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recordbook-llms.txt
- group: other
  href: https://artifacts.apis.io/recordbook/hosts/recordbook-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recordbook-hosts.yml
- group: auth
  href: https://artifacts.apis.io/recordbook/security/recordbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recordbook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recordbook.io/
- group: other
  title: ''
  type: Features
  url: https://recordbook.io/features
- group: commercial
  title: ''
  type: Pricing
  url: https://recordbook.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://recordbook.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.recordbook.io/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.recordbook.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recordbook.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recordbook.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inrekord/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@recordbookapp
- group: operate
  title: ''
  type: IncidentNotification
  url: https://recordbook.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://recordbook.io/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Recordbook (recordbook.io) is an end-user digital register app; its llms.txt index, features, pricing and security pages name no API, developer docs or integrations, and recordbook.io/openapi.json and /docs return 404
  evidence:
  - status: 200
    url: https://recordbook.io/llms.txt
  - status: 404
    url: https://recordbook.io/openapi.json
  - status: 404
    url: https://recordbook.io/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Recordbook is a digital register app for Indian small businesses, operated by Mensa Labs Private Limited and backed by Y Combinator. It replaces paper registers (attendance, stock, udhaar and khata, daily sales, visitor and delivery registers) with structured digital tables on Android and the web, with custom roles and permissions, India-specific column types such as Aadhaar, PAN, GST number and PIN code, and an app in twelve Indian languages. Formerly distributed as Rekord (rekord.in, which now redirects to recordbook.io). Recordbook does not publish a public developer API.
image: https://recordbook.io/images/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Recordbook
nav: Providers
network: true
overview: 'Recordbook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Small Business, Recordkeeping, No-Code, and Inventory.


  Recordbook''s developer surface includes pricing, engineering blog, signup flow, YouTube channel, and 14 more developer resources.'
plans:
- name: Recordbook Plans Pricing
  plan_count: 3
  slug: recordbook-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Recordbook Rate Limits
  slug: recordbook-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 19.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recordbook Domain Security
  slug: recordbook-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Recordbook Vulnerability Disclosure
  slug: recordbook-vulnerability-disclosure
  summary_line: contact published
slug: recordbook
tags:
- Company
- Small Business
- Recordkeeping
- No-Code
- Inventory
- Attendance Tracking
- India
website: https://recordbook.io/
---
