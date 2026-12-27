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
- group: company
  title: ''
  type: Blog
  url: https://www.silanano.com/insights
- group: company
  title: ''
  type: Website
  url: https://silanano.com
- group: agent
  href: https://artifacts.apis.io/sila-nanotechnologies/well-known/sila-nanotechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sila-nanotechnologies-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sila-nanotechnologies/well-known/sila-nanotechnologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sila-nanotechnologies-security.txt
- group: auth
  href: https://artifacts.apis.io/sila-nanotechnologies/security/sila-nanotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sila-nanotechnologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sila-nanotechnologies/security/sila-nanotechnologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sila-nanotechnologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sila-nanotechnologies/well-known/sila-nanotechnologies-security.txt
  title: ''
  type: Security
  url: well-known/sila-nanotechnologies-security.txt
created: '2026-07-17'
description: Sila Nanotechnologies is a next-generation battery materials company founded in 2011 and headquartered in Alameda, California, with a commercial-scale manufacturing plant in Moses Lake, Washington. Sila develops silicon-based anode materials — marketed as Titan Silicon — that replace conventional graphite anodes to increase the energy density of lithium-ion batteries used in consumer electronics, electric vehicles, and other applications. The company was surfaced as a portfolio company of 8VC and Bessemer Venture Partners and added to the API Evangelist network. Sila is a physical materials and manufacturing company and does not publish a public developer API, SDK, or documentation surface; this profile captures its public web and security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sila-nanotechnologies.png
layout: provider
modified: '2026-10-06'
name: Sila Nanotechnologies
nav: Providers
network: true
overview: 'Sila Nanotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Materials, Energy Storage, Silicon Anode, and Manufacturing.


  Sila Nanotechnologies'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sila-nanotechnologies/sila-nanotechnologies-2026-09-02T155445.png
security:
- kind: domain-security
  name: Sila Nanotechnologies Domain Security
  slug: sila-nanotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sila Nanotechnologies Vulnerability Disclosure
  slug: sila-nanotechnologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sila-nanotechnologies
tags:
- Company
- Battery Materials
- Energy Storage
- Silicon Anode
- Manufacturing
- Advanced Materials
- Clean Energy
website: https://silanano.com
---
