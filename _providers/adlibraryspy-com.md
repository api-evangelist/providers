---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    error_semantics: documented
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AdLibrarySpy provides free tools for Shopify store and Meta ads intelligence via a public API.
  name: AdLibrarySpy API
  slug: adlibraryspy-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/adlibraryspy-com/errors/adlibraryspy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adlibraryspy-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/adlibraryspy-com/llms/adlibraryspy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adlibraryspy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/adlibraryspy-com/well-known/adlibraryspy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adlibraryspy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adlibraryspy-com/hosts/adlibraryspy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adlibraryspy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adlibraryspy-com/vendors/adlibraryspy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adlibraryspy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adlibraryspy-com/security/adlibraryspy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adlibraryspy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adlibraryspy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://adlibraryspy.com/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adlibraryspy.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://adlibraryspy.com/signup
- group: start
  title: ''
  type: Login
  url: https://adlibraryspy.com/login
- group: other
  href: https://artifacts.apis.io/adlibraryspy-com/privacy/adlibraryspy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adlibraryspy-com-privacy-policy.yml
coverage:
  checked: '2026-10-31'
  detail: The provider’s documentation site is a JavaScript‑rendered SPA with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://adlibraryspy.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: Follow me on X. The winning ads and stores I find, and what ships next. @sangngqang AdLibrarySpy provides free tools for Shopify store and Meta ads intelligence. Features include MCP, shops directory, trending stores, weekly reports, guides, and comparisons. Built for the community with no card, no trial, and 100% free access.
image: https://adlibraryspy.com/favicon.ico
layout: provider
modified: '2026-10-31'
name: AdLibrarySpy
nav: Providers
network: true
overview: 'AdLibrarySpy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Shopify, Meta Ads, and Community.


  AdLibrarySpy''s developer surface includes documentation, signup flow, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adlibraryspy-com/adlibraryspy-com-2026-12-08T091242.png
security:
- kind: authentication
  name: AdLibrarySpy Authentication
  slug: adlibraryspy-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdLibrarySpy Domain Security
  slug: adlibraryspy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adlibraryspy-com
tags:
- Advertising
- Shopify
- Meta Ads
- Community
website: https://adlibraryspy.com/
---
