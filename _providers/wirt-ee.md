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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/wirt-ee/hosts/wirt-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wirt-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/wirt-ee/vendors/wirt-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wirt-ee-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://wirt.ee/reports/trust/
- group: auth
  href: https://artifacts.apis.io/wirt-ee/security/wirt-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirt-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wirt.ee/
- group: docs
  title: ''
  type: Documentation
  url: https://wirt.ee/services/
- group: commercial
  title: ''
  type: Pricing
  url: https://wirt.ee/hire/
created: '2026-11-28'
description: Wirt OÜ provides consulting and managed services for OpenStack private clouds, Ceph storage solutions, and VyOS firewalls in Estonia. They offer on‑premise AI, hardware‑owned cloud infrastructure, and comprehensive support for universities and enterprises. The company emphasizes GDPR‑compliant data custody, transparent pricing, and open‑source backed implementations, with detailed reports and a public logbook of projects.
image: https://wirt.ee/assets/og-card.png
layout: provider
modified: '2026-11-28'
name: Wirt OÜ
nav: Providers
network: true
overview: 'Wirt OÜ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, OpenStack, Ceph, and VyOS.


  Wirt OÜ''s developer surface includes documentation, pricing, and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wirt OÜ Domain Security
  slug: wirt-ee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wirt-ee
tags:
- Company
- Consulting
- OpenStack
- Ceph
- VyOS
- Estonia
website: https://wirt.ee/
---
