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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/eggnog/hosts/eggnog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eggnog-hosts.yml
- group: other
  href: https://artifacts.apis.io/eggnog/vendors/eggnog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eggnog-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eggnog/security/eggnog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eggnog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eggnog.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eggnog.ai/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eggnog.ai/privacy
created: '2026-12-15'
description: 'Eggnog (Dubb, Inc., doing business as eggnog) is a San Francisco, Y Combinator (Winter 2024) backed company building AI-native entertainment: consumer AI apps where users create and play. Its apps include Taffy (make animations with friends, on the Apple App Store), Enter Time Portal (get dropped somewhere in history and guess where you landed) and Fluffball (see what an adopted pet looked like when it was young). The company launched as a platform for AI-generated video with consistent characters. It publishes no public developer API or documentation.'
image: https://www.eggnog.ai/og-image.png
layout: provider
modified: '2026-12-15'
name: Eggnog
nav: Providers
network: true
overview: Eggnog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Entertainment, Consumer App, and Generative Video.
plans:
- name: Eggnog Plans Pricing
  plan_count: 0
  slug: eggnog-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Eggnog Rate Limits
  slug: eggnog-rate-limits
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eggnog Domain Security
  slug: eggnog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eggnog
tags:
- Company
- Artificial Intelligence
- Entertainment
- Consumer App
- Generative Video
- Mobile App
- Y Combinator
website: https://www.eggnog.ai
---
