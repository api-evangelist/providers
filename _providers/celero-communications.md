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
- group: auth
  href: https://artifacts.apis.io/celero-communications/security/celero-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celero-communications-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://celero.inc/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/celero-communications
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/celero-communications
created: '2026-08-09'
description: Celero Communications is a fabless semiconductor company headquartered in Irvine, California, founded in 2024 by engineering leaders drawn from Marvell, Inphi, Broadcom and ClariPhy. The company designs coherent digital signal processing (DSP) silicon for high-bandwidth, low-power optical interconnect inside AI data centers, targeting the scale-up and scale-out optical links that connect large AI accelerator clusters, and it operates additional design centers in Canada and Argentina. Celero has raised approximately $140 million to date, including a $100 million Series B led by CapitalG, Alphabet's independent growth fund, following seed and Series A rounds led by Sutter Hill Ventures with participation from Valor Equity Partners, Atreides Management and Maverick Silicon. Celero sells hardware components rather than a developer-facing web service; its public web presence at celero.inc is served behind a Cloudflare managed bot challenge, so no developer, documentation, or API
  surface could be read during profiling.
layout: provider
modified: '2026-08-09'
name: Celero Communications
nav: Providers
network: true
overview: Celero Communications is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Coherent DSP, Optical Interconnect, and AI Infrastructure.
random_paper: 32
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Celero Communications Domain Security
  slug: celero-communications-domain-security
  summary_line: TLSv1.3 · DMARC
slug: celero-communications
tags:
- Company
- Semiconductors
- Coherent DSP
- Optical Interconnect
- AI Infrastructure
- Data Center Networking
- Hardware
website: https://celero.inc/
---
