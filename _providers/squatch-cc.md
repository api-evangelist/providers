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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/squatch-cc/security/squatch-cc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/squatch-cc-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/squatch-cc/llms/squatch-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squatch-cc-llms.txt
- group: auth
  href: https://artifacts.apis.io/squatch-cc/well-known/squatch-cc-store-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squatch-cc-store-security.txt
- group: auth
  href: https://artifacts.apis.io/squatch-cc/well-known/squatch-cc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squatch-cc-security.txt
- group: agent
  href: https://artifacts.apis.io/squatch-cc/well-known/squatch-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squatch-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/squatch-cc/hosts/squatch-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/squatch-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/squatch-cc/vendors/squatch-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/squatch-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squatch.cc/terms/
- group: operate
  title: ''
  type: Support
  url: https://squatch.cc/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.squatch.cc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squatch.cc/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://squatch.cc/news/
- group: auth
  href: https://artifacts.apis.io/squatch-cc/security/squatch-cc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/squatch-cc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/squatch-cc/security/squatch-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squatch-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squatch.cc/
coverage:
  checked: '2026-11-25'
  detail: No public API documentation or machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.squatch.cc/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: Squatch CC is a software and app studio based in the Missouri Ozarks. Established in 2025, they build online stores, checkout systems, custom software, databases, search solutions, and mobile apps for phones and watches. Their focus is delivering harmonious, shipped software solutions for businesses.
image: https://squatch.cc/img/og/squatch-stack-og-1200x630.jpg
layout: provider
modified: '2026-11-25'
name: Squatch CC
nav: Providers
network: true
overview: 'Squatch CC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, App Studio, E-Commerce, Missouri, and Ozarks.


  Squatch CC''s developer surface includes support and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Squatch CC Domain Security
  slug: squatch-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Squatch CC Vulnerability Disclosure
  slug: squatch-cc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: squatch-cc
tags:
- Software
- App Studio
- E-Commerce
- Missouri
- Ozarks
website: https://squatch.cc/
---
