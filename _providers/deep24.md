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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/deep24/well-known/deep24-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deep24-well-known.yml
- group: other
  href: https://artifacts.apis.io/deep24/hosts/deep24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deep24-hosts.yml
- group: other
  href: https://artifacts.apis.io/deep24/vendors/deep24-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deep24-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://deep24.com
- group: operate
  title: ''
  type: Support
  url: https://deep24.com/support
- group: other
  title: ''
  type: Research
  url: https://deep24.com/research
- group: other
  title: ''
  type: Download
  url: https://deep24.com/Deep24.dmg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deep24.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deep24.com/privacy
- group: auth
  href: https://artifacts.apis.io/deep24/security/deep24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deep24-domain-security.yml
created: '2026-12-15'
description: Deep24 is a Y Combinator-backed company building a macOS app platform where users describe an app in a sentence and their own coding agents (Claude Code, Codex, Cursor, Gemini CLI) or Deep24's managed runtime build it as a native Mac app. Apps in its store can be downloaded and remixed, request approved capabilities such as capture, calendar, files and audio, and expose an adapter so agents can operate them directly. Its research arm runs real businesses as testbeds for AI agents. No public API, developer documentation or API reference is published on deep24.com.
image: https://deep24.com/favicon-light.ico
layout: provider
modified: '2026-12-15'
name: Deep24
nav: Providers
network: true
overview: 'Deep24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, macOS, and App Builder.


  Deep24''s developer surface includes support and 9 more developer resources.'
plans:
- name: Deep24 Plans Pricing
  plan_count: 0
  slug: deep24-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Deep24 Rate Limits
  slug: deep24-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deep24 Domain Security
  slug: deep24-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deep24
tags:
- Company
- Artificial Intelligence
- AI Agents
- macOS
- App Builder
- Desktop Applications
- Y Combinator
website: https://deep24.com
---
