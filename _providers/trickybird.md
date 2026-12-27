---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-native interfaces for TrickyBird: a structured llms.txt and a documented WebMCP in-page tool surface. No REST/OpenAPI/GraphQL/Postman contract and no remote MCP server.'
  name: TrickyBird Agent Surface
  slug: trickybird-agent-surface
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://trickybird.com/faq
- group: company
  title: ''
  type: Website
  url: https://trickybird.com
- group: auth
  href: https://artifacts.apis.io/trickybird/security/trickybird-security-contact.yml
  title: Security contact published (security.txt; no vulnerability disclosure policy)
  type: Security
  url: security/trickybird-security-contact.yml
- group: auth
  href: https://artifacts.apis.io/trickybird/security/trickybird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trickybird-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trickybird/well-known/trickybird-well-known.yml
  title: Probed /.well-known/ index (1 served document, security.txt)
  type: WellKnown
  url: well-known/trickybird-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trickybird/well-known/trickybird-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trickybird-security.txt
- group: commercial
  href: https://artifacts.apis.io/trickybird/plans/trickybird-plans-pricing.yml
  title: Free product, no paid tier (published session limits recorded)
  type: Plans
  url: plans/trickybird-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trickybird/rate-limits/trickybird-rate-limits.yml
  title: Published session/runtime limits (no numeric figures or headers documented)
  type: RateLimits
  url: rate-limits/trickybird-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://trickybird.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trickybird.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trickybird.com/privacy
- group: commercial
  href: https://artifacts.apis.io/trickybird/terms/trickybird-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trickybird-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trickybird/privacy/trickybird-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trickybird-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trickybird/eligibility/trickybird-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trickybird-eligibility.yml
created: '2026-09-09'
description: 'Free web proxy to open blocked sites in a normal browser tab with no account and no install. Exposes agent-native surfaces only: an llms.txt and an in-page WebMCP tool surface (12 named tools across specific pages, as listed in the ItemList JSON-LD at https://trickybird.com/webmcp). It publishes no HTTP API for third parties.'
image: https://trickybird.com/opengraph-image?v=cp-v0.6.3
layout: provider
modified: '2026-10-05'
name: TrickyBird
nav: Providers
network: true
overview: 'TrickyBird is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include web proxy, Unblock, No-install, Browser, and Agent-Native.


  TrickyBird''s developer surface includes pricing, support, and 12 more developer resources.'
plans:
- name: TrickyBird Plans Pricing
  plan_count: 1
  slug: trickybird-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: TrickyBird Rate Limits
  slug: trickybird-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 25.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trickybird/trickybird-2026-10-11T131150.png
security:
- kind: domain-security
  name: TrickyBird Domain Security
  slug: trickybird-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trickybird
tags:
- web proxy
- Unblock
- No-install
- Browser
- Agent-Native
- WebMCP
- llms.txt
- Privacy
- network filtering circumvention
website: https://trickybird.com
---
