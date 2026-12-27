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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tapclicks/llms/tapclicks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapclicks-llms.txt
- group: agent
  href: https://artifacts.apis.io/tapclicks/well-known/tapclicks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tapclicks-well-known.yml
- group: other
  href: https://artifacts.apis.io/tapclicks/hosts/tapclicks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tapclicks-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapclicks/vendors/tapclicks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tapclicks-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.tapclicks.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tapclicks.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.tapclicks.com/platform/tapclicks-for-google-sheets/sign-up
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tapclicks.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.tapclicks.com/hc/en-us/articles/360040956674
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.tapclicks.com/v2/6.27/index.html
- group: auth
  href: https://artifacts.apis.io/tapclicks/security/tapclicks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapclicks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tapclicks.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.tapclicks.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.tapclicks.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tapclicks.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tapclicks.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tapclicks.com/terms-of-use
coverage:
  checked: '2026-12-23'
  detail: Provider docs pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.tapclicks.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-23'
description: TapClicks provides an AI‑powered marketing intelligence platform that automates reporting, unifies data across agencies, brands, franchises and media companies, and delivers actionable insights through dashboards, AI‑generated narratives, and integrations with major ad and analytics tools. The solution helps marketers scale without adding headcount, offering features such as smart reporting, cross‑channel governance, and customizable AI assistants.
image: https://media.cmsmax.cloud/0JNhpmAk3d3xnEUas8x32TjG/the-all-in-one-smart-marketing-platform-1.png
layout: provider
modified: '2026-12-23'
name: Tapclicks
nav: Providers
network: true
overview: 'Tapclicks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing Intelligence, Analytics, Reporting, Agencies, and Brands.


  Tapclicks'' developer surface includes support, signup flow, getting-started guide, API reference, documentation, engineering blog, pricing, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tapclicks Domain Security
  slug: tapclicks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tapclicks
tags:
- Marketing Intelligence
- Analytics
- Reporting
- Agencies
- Brands
- E-Commerce
- Healthcare
- Media
website: https://www.tapclicks.com
---
