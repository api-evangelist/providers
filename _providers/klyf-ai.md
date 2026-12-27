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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Klyf AI provides read‑only YouTube analytics via its platform.
  name: Klyf API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/klyf-ai/well-known/klyf-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klyf-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/klyf-ai/hosts/klyf-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klyf-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/klyf-ai/vendors/klyf-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klyf-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://klyf.ai/help
- group: auth
  href: https://artifacts.apis.io/klyf-ai/security/klyf-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klyf-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klyf.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klyf.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klyf.ai/terms
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.klyf.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Klyf provides an AI-powered YouTube analytics assistant that connects to creators’ YouTube channels via Google OAuth to read channel data, comments, and performance metrics. It delivers plain‑language recommendations on video topics, titles, thumbnails, audience demographics, and growth strategies, helping creators improve engagement and subscriber growth without manual data analysis. The service is read‑only by default, respects user privacy, and does not train its models on accessed data.
image: https://klyf.ai/opengraph-image?fffcf3ab877a3fd4
layout: provider
modified: '2026-11-13'
name: Klyf
nav: Providers
network: true
overview: 'Klyf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, YouTube, Analytics, Creator Tools, and Video Optimization.


  Klyf''s developer surface includes support and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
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
screenshot: https://apis.io/screenshots/klyf-ai/klyf-ai-2026-12-08T223054.png
security:
- kind: domain-security
  name: Klyf Domain Security
  slug: klyf-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klyf-ai
tags:
- Artificial Intelligence
- YouTube
- Analytics
- Creator Tools
- Video Optimization
- Company
website: https://klyf.ai/
---
