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
- group: auth
  title: ''
  type: Compliance
  url: https://trust.switchon.io/
- group: other
  href: https://artifacts.apis.io/switchon/hosts/switchon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/switchon-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://switchon.io/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.switchon.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://switchon.io/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/switchon/security/switchon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/switchon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/switchon/security/switchon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switchon.io/
coverage:
  checked: '2026-12-19'
  detail: MCP endpoint https://trust.switchon.io/mcp returned 403, indicating authentication is required for API access.
  evidence:
  - status: 403
    url: https://trust.switchon.io/mcp
  reason: auth-required
  state: gated
created: '2026-12-18'
description: SwitchOn provides AI‑powered visual quality inspection for manufacturers, enabling zero‑defect production through fast, accurate defect detection and model training. Their platform inspects parts at high speed, reduces cost of poor quality, and offers customizable solutions across industries.
image: https://switchon.io/wp-content/uploads/2024/11/particle-glob.svg
layout: provider
modified: '2026-12-18'
name: Switchon
nav: Providers
network: true
overview: 'Switchon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Quality Inspection, Manufacturing, Computer Vision, and Startups.


  Switchon''s developer surface includes support and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Switchon Domain Security
  slug: switchon-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Switchon Trust Center
  slug: switchon-trust-center
  summary_line: SOC 2
slug: switchon
tags:
- Artificial Intelligence
- Quality Inspection
- Manufacturing
- Computer Vision
- Startups
website: https://switchon.io/
---
