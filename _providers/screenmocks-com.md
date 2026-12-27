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
api_count: 1
apis:
- description: ScreenMocks provides a browser-based tool for designing App Store and Play Store screenshots, with an MCP server API referenced in the documentation.
  name: ScreenMocks API
  slug: screenmocks-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/screenmocks-com/plans/screenmocks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenmocks-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenmocks-com/conformance/screenmocks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenmocks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screenmocks-com/llms/screenmocks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenmocks-com-llms.txt
- group: other
  href: https://artifacts.apis.io/screenmocks-com/hosts/screenmocks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenmocks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenmocks-com/vendors/screenmocks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenmocks-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/screenmocks-com/security/screenmocks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenmocks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenmocks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.screenmocks.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.screenmocks.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.screenmocks.com/blog
- group: company
  title: ''
  type: About
  url: https://www.screenmocks.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.screenmocks.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.screenmocks.com/terms
coverage:
  checked: '2026-11-24'
  detail: Documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.screenmocks.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScreenMocks provides a tool that turns raw app screenshots into polished, localized App Store sets. It offers editable templates, real device frames, and exports in all 48 App Store locales for developers publishing on Apple and Google stores.
image: https://www.screenmocks.com/og.png
layout: provider
modified: '2026-11-23'
name: ScreenMocks
nav: Providers
network: true
overview: 'ScreenMocks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include App Store screenshots, Localization, Templates, Device frames, and Developer Tools.


  ScreenMocks'' developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: ScreenMocks Plans Pricing
  plan_count: 3
  slug: screenmocks-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScreenMocks Domain Security
  slug: screenmocks-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: screenmocks-com
tags:
- App Store screenshots
- Localization
- Templates
- Device frames
- Developer Tools
website: https://screenmocks.com/
---
