---
access_model:
  confidence: low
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/endlessai-org/hosts/endlessai-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endlessai-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/endlessai-org/vendors/endlessai-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/endlessai-org-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://doc.endlessai.org/
- group: auth
  href: https://artifacts.apis.io/endlessai-org/security/endlessai-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endlessai-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://endlessai.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endlessai.org/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.endlessai.org/
- group: other
  href: https://artifacts.apis.io/endlessai-org/privacy/endlessai-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/endlessai-org-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: Endless Whiteboard provides a cross‑platform whiteboard app but does not expose a public API.
  evidence:
  - status: 200
    url: https://doc.endlessai.org/
  reason: tenant-only
  state: none
created: '2026-11-06'
description: Endless Whiteboard is a fast, cross‑platform whiteboard application that runs on iPad, iPhone, Mac, Android, Windows, and Linux. It supports Apple Pencil, PDF import, infinite canvas, page switching, and easy export or sharing. The app is designed for real‑time collaboration and personal note‑taking, offering a smooth drawing experience across devices.
image: https://endlessai.org/og-image.png
layout: provider
modified: '2026-11-07'
name: Endless Whiteboard
nav: Providers
network: true
overview: 'Endless Whiteboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Whiteboard, Collaboration, Productivity, Cross-Platform, and Drawing.


  Endless Whiteboard''s developer surface includes documentation, support, and 6 more developer resources.'
plans:
- name: Endless Whiteboard Plans Pricing
  plan_count: 0
  slug: endlessai-org-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Endless Whiteboard Rate Limits
  slug: endlessai-org-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Endless Whiteboard Authentication
  slug: endlessai-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Endless Whiteboard Domain Security
  slug: endlessai-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: endlessai-org
tags:
- Whiteboard
- Collaboration
- Productivity
- Cross-Platform
- Drawing
website: https://endlessai.org/
---
