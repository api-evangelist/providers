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
- group: start
  title: ''
  type: SignUp
  url: https://streetbees.com/resources/register-moments-that-matter-how-gen-z-millennials-shape-their-digital-and-daily-life
- group: other
  href: https://artifacts.apis.io/streetbees/hosts/streetbees-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streetbees-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://streetbees.com/sbx/news
- group: auth
  href: https://artifacts.apis.io/streetbees/security/streetbees-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streetbees-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.streetbees.com/
- group: company
  title: ''
  type: Blog
  url: https://streetbees.com/sbx/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streetbees.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streetbees.com/legal/privacy-policy-clients-and-suppliers/
coverage:
  checked: '2026-12-23'
  detail: Streetbees.com Limited is in administration, the SBX platform host sbx.streetbees.com no longer resolves, and the streetbees.com privacy notice states Research Workbench LLC acquired the Streetbees technology and domain to build MRxcite; no API was ever published.
  evidence:
  - status: 200
    url: https://streetbees.com/legal/privacy-notice/
  - status: 0
    url: https://sbx.streetbees.com/users/sign_in
  - status: 200
    url: https://www.streetbees.com/
  reason: defunct
  state: none
created: '2026-12-23'
description: Streetbees (Streetbees.com Limited, London) built SBX, an end-to-end consumer market research platform that collected moments, photos and video from a crowd of everyday consumers ("bees") through the Streetbees mobile app and analysed them for brands. Backed by Atomico. The company is now in administration, its SBX platform hosts no longer resolve, and Research Workbench LLC has acquired the Streetbees technology and the streetbees.com domain to develop into MRxcite. No public API was published.
layout: provider
modified: '2026-12-23'
name: Streetbees
nav: Providers
network: true
overview: 'Streetbees is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Research, Consumer Insights, Survey Platform, Crowdsourcing, and Mobile App.


  Streetbees'' developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Streetbees Domain Security
  slug: streetbees-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streetbees
tags:
- Market Research
- Consumer Insights
- Survey Platform
- Crowdsourcing
- Mobile App
- Defunct
website: https://www.streetbees.com/
---
