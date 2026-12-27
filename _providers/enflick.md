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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for TextNow services as provided on the help site.
  name: TextNow API
  slug: textnow-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/enflick/plans/enflick-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enflick-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/enflick/well-known/enflick-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enflick-well-known.yml
- group: other
  href: https://artifacts.apis.io/enflick/hosts/enflick-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enflick-hosts.yml
- group: other
  href: https://artifacts.apis.io/enflick/vendors/enflick-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enflick-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.textnow.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.textnow.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.textnow.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.textnow.com/press
- group: start
  title: ''
  type: Login
  url: https://www.textnow.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.textnow.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.textnow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/textnow
- group: auth
  href: https://artifacts.apis.io/enflick/security/enflick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enflick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.textnow.com
coverage:
  checked: '2026-12-01'
  detail: Help center pages are rendered via JavaScript and provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://help.textnow.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Enflick is the internal brand name used by TextNow for its Android application (package com.enflick.android.TextNow). The app provides free calling and texting services over 5G networks in the United States, with optional data plans. Users can obtain a free phone number, manage plans, and access features such as international calling, voicemail, and messaging through the TextNow platform. Enflick’s services are delivered via the TextNow infrastructure and are marketed under the TextNow brand.
layout: provider
modified: '2026-12-01'
name: Enflick
nav: Providers
network: true
overview: 'Enflick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Enflick''s developer surface includes support, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Enflick Plans Pricing
  plan_count: 7
  slug: enflick-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 19.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Enflick Domain Security
  slug: enflick-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enflick
tags:
- Company
website: https://www.textnow.com
---
