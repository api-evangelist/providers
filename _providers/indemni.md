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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/indemni/well-known/indemni-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indemni-well-known.yml
- group: other
  href: https://artifacts.apis.io/indemni/hosts/indemni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indemni-hosts.yml
- group: other
  href: https://artifacts.apis.io/indemni/vendors/indemni-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indemni-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indemni.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.indemni.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indemni.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.indemni.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.indemni.com/
- group: auth
  href: https://artifacts.apis.io/indemni/security/indemni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indemni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.indemni.com
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or machine-readable contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.indemni.com
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Indemni provides driver verification, shipment risk management, and evidence preservation solutions for freight brokers, shippers, and third‑party logistics providers. Their platform enables real‑time monitoring of deliveries, automated compliance checks, and secure documentation of transport events, helping companies reduce fraud, improve safety, and streamline insurance claims. Founded as a Y‑Combinator‑backed startup, Indemni combines AI‑driven analytics with a user‑friendly dashboard to deliver actionable insights across the freight ecosystem.
image: https://www.indemni.com/images/home-social.jpg
layout: provider
modified: '2026-12-17'
name: Indemni
nav: Providers
network: true
overview: 'Indemni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Driver Verification, Shipment Risk, Logistics, and AI Analytics.


  Indemni''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Indemni Domain Security
  slug: indemni-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: indemni
tags:
- Company
- Driver Verification
- Shipment Risk
- Logistics
- AI Analytics
website: https://www.indemni.com
---
