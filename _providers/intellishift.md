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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/intellishift/conformance/intellishift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intellishift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intellishift/llms/intellishift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intellishift-llms.txt
- group: agent
  href: https://artifacts.apis.io/intellishift/well-known/intellishift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intellishift-well-known.yml
- group: other
  href: https://artifacts.apis.io/intellishift/hosts/intellishift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intellishift-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intellishift.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intellishift.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://intellishift.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://intellishift.com/resources/blog/a-dedicated-project-manager-is-the-linchpin-for-client-onboarding/
- group: auth
  href: https://artifacts.apis.io/intellishift/security/intellishift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellishift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intellishift.com/
- group: company
  title: ''
  type: Blog
  url: https://intellishift.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://intellishift.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://intellishift.com/contact
coverage:
  checked: '2026-11-15'
  detail: Developer documentation redirects to a login page, preventing public access to API details.
  evidence:
  - status: 200
    url: https://app.intellishift.com
  reason: auth-required
  state: gated
created: '2026-11-15'
description: IntelliShift provides a unified fleet intelligence platform that combines telematics, AI dash‑cams, maintenance, compliance, safety, and analytics into a single solution for fleet managers, safety managers, and operations leaders. Their cloud‑based software offers GPS tracking, asset monitoring, sensor data, ELD compliance, AI video safety, fuel management, and fleet health tools, aiming to replace disjointed tools with an integrated, user‑friendly system.
image: https://intellishift.com/wp-content/uploads/2024/10/cropped-IntelliShift_Profile.jpg
layout: provider
modified: '2026-11-15'
name: IntelliShift
nav: Providers
network: true
overview: 'IntelliShift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Telematics, AI Dashcams, Compliance, and Analytics.


  IntelliShift''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellishift/intellishift-2026-12-08T220919.png
security:
- kind: domain-security
  name: IntelliShift Domain Security
  slug: intellishift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intellishift
tags:
- Fleet Management
- Telematics
- AI Dashcams
- Compliance
- Analytics
website: https://intellishift.com/
---
