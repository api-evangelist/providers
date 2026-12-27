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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for King digital entertainment services
  name: King API
  slug: king-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/king-com/well-known/king-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/king-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/king-com/hosts/king-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/king-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/king-com/vendors/king-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/king-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/king-com/packages/king-com-packages.yml
  title: ''
  type: SDKs
  url: packages/king-com-packages.yml
- group: build
  href: https://artifacts.apis.io/king-com/packages/king-com-packages.yml
  title: ''
  type: Packages
  url: packages/king-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://king.com/termsAndConditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://king.com/privacyPolicy
- group: company
  title: ''
  type: Newsroom
  url: https://community.king.com/en/lounge/categories/news
- group: start
  title: ''
  type: Login
  url: https://community.king.com/en/entry/signin
- group: other
  title: ''
  type: Leadership
  url: https://www.king.com/corporate-and-media/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://community.king.com/guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/king
- group: auth
  href: https://artifacts.apis.io/king-com/security/king-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/king-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://king.com/
- group: commercial
  href: https://artifacts.apis.io/king-com/terms/king-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/king-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/king-com/privacy/king-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/king-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/king-com/eligibility/king-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/king-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/king-com/ai-preferences/king-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/king-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/king-com/data-license/king-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/king-com-data-license.yml
coverage:
  checked: '2026-10-15'
  detail: Community docs return redirects and no OpenAPI spec, indicating JavaScript‑rendered documentation.
  evidence:
  - status: 302
    url: https://community.king.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: King operates a leading digital entertainment company offering popular casual games like Candy Crush Saga, Farm Heroes, and Bubble Witch across web, mobile, and tablet platforms. With millions of daily active users worldwide, King delivers engaging, free‑to‑play experiences that sync progress across devices, fostering a vibrant community of players. The company focuses on fun, accessible gaming and continuous innovation in the online gaming space.
layout: provider
modified: '2026-10-14'
name: King
nav: Providers
network: true
overview: 'King is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Casual Games, Mobile, and Online.


  King''s developer surface includes getting-started guide and 18 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.75
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/king-com/king-com-2026-11-03T134420.png
security:
- kind: domain-security
  name: King Domain Security
  slug: king-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: king-com
tags:
- Company
- Gaming
- Casual Games
- Mobile
- Online
website: https://king.com/
---
