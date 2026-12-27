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
- group: company
  title: ''
  type: Website
  url: https://www.rcom.co.in/
- group: operate
  title: ''
  type: Support
  url: https://www.rcom.co.in/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.rcom.co.in/media-center/
- group: auth
  href: https://artifacts.apis.io/rcom/security/rcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rcom-domain-security.yml
created: '2026-07-17'
description: Rcom (Reliance Communications, RCOM) is an Indian telecommunications and digital infrastructure company providing enterprise connectivity, voice, and data-center services. Its portfolio spans dedicated internet access and DDoS protection, IP transit, MPLS VPN, Ethernet and leased lines, cloud networking (Cloud X Fusion / Cloud X WAN), enterprise voice (E1 PRI, SIP trunk, IP Centrex), cloud telephony and hosted contact centers, toll-free and global access numbers, audio/web conferencing, colocation and managed data-center services, and global subsea cable networks via its Global Cloud Xchange subsidiary. The company surfaced in the API Evangelist network as a portfolio lead; enrichment confirms an enterprise service business with customer and billing portals but no public developer program, API surface, or well-known discovery documents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rcom.png
layout: provider
modified: '2026-07-20'
name: Rcom
nav: Providers
network: true
overview: 'Rcom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Enterprise, Networking, and Data Center.


  Rcom''s developer surface includes support, engineering blog, and 2 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.88
      facet: regulatory
      mean: 20.4
      score: 1.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rcom/rcom-2026-09-02T153004.png
security:
- kind: domain-security
  name: Rcom Domain Security
  slug: rcom-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rcom
tags:
- Company
- Telecommunications
- Enterprise
- Networking
- Data Center
- Cloud
- Connectivity
- Voice
- India
website: https://www.rcom.co.in/
---
