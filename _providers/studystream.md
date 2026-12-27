---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/studystream/plans/studystream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/studystream-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/studystream/security/studystream-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/studystream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/studystream/well-known/studystream-studystream-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/studystream-studystream-security.txt
- group: auth
  href: https://artifacts.apis.io/studystream/well-known/studystream-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/studystream-security.txt
- group: agent
  href: https://artifacts.apis.io/studystream/well-known/studystream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studystream-well-known.yml
- group: other
  href: https://artifacts.apis.io/studystream/hosts/studystream-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/studystream-hosts.yml
- group: build
  href: https://artifacts.apis.io/studystream/integrations/studystream-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/studystream-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/studystream/vendors/studystream-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/studystream-vendors.yml
- group: auth
  href: https://artifacts.apis.io/studystream/security/studystream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/studystream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/studystream/security/studystream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studystream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studystream.live
- group: company
  title: ''
  type: Blog
  url: https://www.studystream.live/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.studystream.live/hc/help/en/categories/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.studystream.live/
- group: start
  title: ''
  type: Login
  url: https://app.studystream.live/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.studystream.live/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.studystream.live/policies/terms-and-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://help.studystream.live/hc/help/articles/1785847584-plans-and-daily-focus-room-time-limits
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/studystream-live
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.studystream.live/policies/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.studystream.live/policies/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.studystream.live/policies/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://help.studystream.live/hc/help/articles/1785847584-reporting-users-blocking-and-appealing-bans
coverage:
  checked: '2026-12-24'
  detail: StudyStream is a consumer co-studying app whose site, sitemap and help center document no API, SDK or MCP server; api.studystream.live and app hosts expose no OpenAPI, GraphQL or MCP contract and the only machine-facing surface is security.txt.
  evidence:
  - status: 200
    url: https://www.studystream.live/sitemap.xml
  - status: 200
    url: https://help.studystream.live/
  - status: 404
    url: https://www.studystream.live/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: StudyStream (operated by Knowledge Collective Ltd, London; Y Combinator S21) is a virtual co-studying platform where students and professionals study live alongside strangers in camera-on focus rooms, with a Pomodoro timer, streaks, pins, goals, community feeds and direct messaging, delivered on the web and iOS/Android apps under a Free tier and paid Premium and Buddy subscriptions. It does not publish a public developer API, SDK or MCP server.
image: https://www.studystream.live/assets/images/og/home.png
layout: provider
modified: '2026-12-24'
name: StudyStream
nav: Providers
network: true
overview: 'StudyStream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Productivity, and Study.


  StudyStream''s developer surface includes engineering blog, getting-started guide, support, pricing, and 19 more developer resources.'
plans:
- name: StudyStream Plans Pricing
  plan_count: 4
  slug: studystream-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: StudyStream Rate Limits
  slug: studystream-rate-limits
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 18.4
      score: 36.7
      weight: 0.15
    base: 23.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StudyStream Domain Security
  slug: studystream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StudyStream Vulnerability Disclosure
  slug: studystream-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: studystream
tags:
- Company
- Education
- EdTech
- Productivity
- Study
- Community
- Consumer
- Y Combinator
website: https://studystream.live
---
