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
- description: Capsule provides AI‑powered video agent APIs (private/internal).
  name: Capsule API
  slug: capsule-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/capsule-video/llms/capsule-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capsule-video-llms.txt
- group: auth
  href: https://artifacts.apis.io/capsule-video/well-known/capsule-video-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capsule-video-support-security.txt
- group: agent
  href: https://artifacts.apis.io/capsule-video/well-known/capsule-video-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capsule-video-well-known.yml
- group: other
  href: https://artifacts.apis.io/capsule-video/hosts/capsule-video-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capsule-video-hosts.yml
- group: other
  href: https://artifacts.apis.io/capsule-video/vendors/capsule-video-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capsule-video-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capsule.video/terms
- group: operate
  title: ''
  type: Support
  url: https://support.capsule.video/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capsule.video/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://capsule.video/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://capsule.video/changelog
- group: company
  title: ''
  type: Blog
  url: https://capsule.video/blog/articles
- group: docs
  title: ''
  type: Documentation
  url: https://dev.capsule.video/
- group: auth
  href: https://artifacts.apis.io/capsule-video/security/capsule-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capsule-video-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capsule.video/
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint https://mcp.capsule.video/mcp returned 401, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://mcp.capsule.video/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: Capsule provides AI‑powered video agents that transform calls, documents, decks, and updates into on‑brand video content at scale. Designed for enterprise teams, the platform automates video creation, ensuring consistent branding and collaborative workflows. It integrates with existing tools to streamline communication, boost engagement, and reduce production effort across sales, marketing, and internal communications.
image: https://capsule.video/blog/assets/og-marketing.png?v=4
layout: provider
modified: '2026-12-13'
name: Capsule
nav: Providers
network: true
overview: 'Capsule is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Automation, and Enterprise.


  Capsule''s developer surface includes support, pricing, changelog, engineering blog, documentation, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 19.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Capsule Domain Security
  slug: capsule-video-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capsule-video
tags:
- Company
- Video
- Artificial Intelligence
- Automation
- Enterprise
website: https://capsule.video/
---
