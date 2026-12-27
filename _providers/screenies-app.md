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
api_count: 1
apis:
- description: API reference for Screenies, providing endpoints for generating app store screenshots.
  name: Screenies API
  slug: screenies-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/screenies-app/plans/screenies-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenies-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/screenies-app/llms/screenies-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenies-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenies-app/well-known/screenies-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenies-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenies-app/hosts/screenies-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenies-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenies-app/vendors/screenies-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenies-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenies.app/terms
- group: operate
  title: ''
  type: Support
  url: https://screenies.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenies.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://screenies.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://screenies.app/apps/news
- group: start
  title: ''
  type: Login
  url: https://screenies.app/login
- group: company
  title: ''
  type: Blog
  url: https://screenies.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://screenies.app/apps/reference
- group: auth
  href: https://artifacts.apis.io/screenies-app/security/screenies-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenies-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenies.app/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.screenies.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Screenies provides an AI-powered service that generates professional App Store and Google Play screenshot sets from uploaded app screenshots. Users can customize headlines, localize content, and export designs, with pricing starting at $9 and no subscription required. The platform supports both new app screenshots and existing app store listings, offering a quick, design‑free solution for app marketers and developers.
image: https://screenies.app/og-image.png
layout: provider
modified: '2026-11-23'
name: Screenies
nav: Providers
network: true
overview: 'Screenies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Screenshot Generator, App Marketing, and Design.


  Screenies'' developer surface includes support, pricing, engineering blog, API reference, and 11 more developer resources.'
plans:
- name: Screenies Plans Pricing
  plan_count: 4
  slug: screenies-app-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Screenies Domain Security
  slug: screenies-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: screenies-app
tags:
- Company
- Artificial Intelligence
- Screenshot Generator
- App Marketing
- Design
- Software-as-a-Service
website: https://screenies.app/
---
