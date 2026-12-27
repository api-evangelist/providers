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
- description: API reference for Ad Radar services.
  name: Ad Radar API
  slug: ad-radar-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ad-radar-dev/llms/ad-radar-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ad-radar-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/ad-radar-dev/well-known/ad-radar-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ad-radar-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/ad-radar-dev/hosts/ad-radar-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ad-radar-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ad-radar-dev/vendors/ad-radar-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ad-radar-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ad-radar-dev/security/ad-radar-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ad-radar-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ad-radar.dev/
- group: company
  title: ''
  type: Blog
  url: https://ad-radar.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ad-radar.dev/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ad-radar.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ad-radar.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://ad-radar.dev/support
- group: commercial
  href: https://artifacts.apis.io/ad-radar-dev/terms/ad-radar-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ad-radar-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ad-radar-dev/privacy/ad-radar-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ad-radar-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ad-radar-dev/eligibility/ad-radar-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ad-radar-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ad-radar-dev/ai-preferences/ad-radar-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ad-radar-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ad-radar-dev/data-license/ad-radar-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ad-radar-dev-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract found despite accessible documentation.
  evidence:
  - status: 200
    url: https://ad-radar.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Ad Radar provides a tool to discover winning Facebook ads quickly. It tracks Meta ads for hundreds of brands, estimates spend, flags scaling ads, and breaks down creative hooks. Users can explore ad performance, filter by niche, and integrate with Claude via an MCP server for AI‑assisted research.
image: https://ad-radar.dev/assets/og.png
layout: provider
modified: '2026-10-31'
name: Ad Radar
nav: Providers
network: true
overview: 'Ad Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Artificial Intelligence, Competitive Intelligence, and Social Media.


  Ad Radar''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ad-radar-dev/ad-radar-dev-2026-12-08T090951.png
security:
- kind: domain-security
  name: Ad Radar Domain Security
  slug: ad-radar-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ad-radar-dev
tags:
- Advertising
- Marketing
- Artificial Intelligence
- Competitive Intelligence
- Social Media
website: https://ad-radar.dev/
---
