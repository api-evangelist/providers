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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bykea/well-known/bykea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bykea-security.txt
- group: agent
  href: https://artifacts.apis.io/bykea/well-known/bykea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bykea-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bykea/security/bykea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bykea-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bykea.com/security
- group: auth
  href: https://artifacts.apis.io/bykea/security/bykea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bykea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bykea.com
created: '2026-07-17'
description: Bykea is a Karachi-based Pakistani mobility and logistics super-app that offers app-hailed motorbike rides, on-demand parcel and food delivery, cash pickup and drop-off, and digital payments across major Pakistani cities. It connects a large network of motorbike captains with riders and merchants, positioning itself as a low-cost transport, last-mile logistics, and financial services platform for the mass market. Backed by Prosus Ventures (Naspers), Bykea was added to the API Evangelist network as a mobility-sector portfolio lead; this profile has been enriched with the provider's public security surface (a live RFC 9116 security.txt and a HackerOne bug bounty program) and domain-security posture. No public developer portal, OpenAPI, or partner API documentation is exposed - the primary web surface sits behind Cloudflare bot protection.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bykea.png
layout: provider
modified: '2026-07-18'
name: Bykea
nav: Providers
network: true
overview: Bykea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Logistics, Delivery, and Ride Hailing.
random_paper: 4
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bykea Domain Security
  slug: bykea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bykea Vulnerability Disclosure
  slug: bykea-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: bykea
tags:
- Company
- Mobility
- Logistics
- Delivery
- Ride Hailing
- Payments
- Pakistan
website: https://bykea.com
---
