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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/t-mobile-sl/well-known/t-mobile-sl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/t-mobile-sl-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.t-mobile.com/
- group: agent
  href: https://artifacts.apis.io/t-mobile-sl/llms/t-mobile-sl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/t-mobile-sl-llms.txt
- group: other
  href: https://artifacts.apis.io/t-mobile-sl/hosts/t-mobile-sl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/t-mobile-sl-hosts.yml
- group: other
  href: https://artifacts.apis.io/t-mobile-sl/vendors/t-mobile-sl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/t-mobile-sl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devedge.t-mobile.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.t-mobile.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.t-mobile.com/benefits/live-translation/signup-limit-reached
- group: auth
  title: ''
  type: Security
  url: https://www.t-mobile.com/cards/money/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.t-mobile.com/privacy-center/our-practices/privacy-policy?INTNAV=fNav%3APrivacyPolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.t-mobile.com/home-internet/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.t-mobile.com/news/archive/lte
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.t-mobile.com/tfb/apis/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.t-mobile.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/t-mobile
- group: auth
  href: https://artifacts.apis.io/t-mobile-sl/security/t-mobile-sl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/t-mobile-sl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/t-mobile-sl/security/t-mobile-sl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-mobile-sl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.t-mobile.com
coverage:
  checked: '2026-12-20'
  detail: Developer portal returns HTML SPA without a machine‑readable OpenAPI, GraphQL or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://developer.t-mobile.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: 'T-Mobile SL is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-20'
name: T-Mobile
nav: Providers
network: true
overview: 'T-Mobile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Plans, 5G, Home Internet, Devices, and Business Phone.


  T-Mobile''s developer surface includes support, signup flow, pricing, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: T-Mobile Domain Security
  slug: t-mobile-sl-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: T-Mobile Trust Center
  slug: t-mobile-sl-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: t-mobile-sl
tags:
- Mobile Plans
- 5G
- Home Internet
- Devices
- Business Phone
- Prepaid
- Wireless
- Accessories
website: https://www.t-mobile.com
---
