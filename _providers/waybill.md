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
  href: https://artifacts.apis.io/waybill/hosts/waybill-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waybill-hosts.yml
- group: build
  href: https://artifacts.apis.io/waybill/integrations/waybill-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/waybill-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/waybill/vendors/waybill-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waybill-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.waybill.to/
- group: auth
  href: https://artifacts.apis.io/waybill/security/waybill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waybill-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.waybill.to/limited-access
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waybill.to/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waybill.to/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@waybill.to
created: '2026-12-24'
description: 'Waybill (waybill.to) is a Y Combinator-backed (S26) startup offering "procurement on autopilot" for hardware teams: a customer states what they want and approves the payment, and Waybill handles everything in between -- supplier sourcing, negotiation, freight, customs, delivery and inventory -- working from tools such as email, Slack, WhatsApp and CAD/EDA environments. Access is currently offered through a limited-access signup; no public API or developer documentation is published.'
image: https://waybill.to/og.png
layout: provider
modified: '2026-12-24'
name: Waybill
nav: Providers
network: true
overview: 'Waybill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Supply Chain, Logistics, and Sourcing.


  Waybill''s developer surface includes signup flow, support, and 7 more developer resources.'
plans:
- name: Waybill Plans Pricing
  plan_count: 0
  slug: waybill-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Waybill Rate Limits
  slug: waybill-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Waybill Domain Security
  slug: waybill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waybill
tags:
- Company
- Procurement
- Supply Chain
- Logistics
- Sourcing
- Hardware
- Y Combinator
website: https://www.waybill.to/
---
