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
  href: https://artifacts.apis.io/cyrus-biotechnology/security/cyrus-biotechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyrus-biotechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cyrusbio.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.cyrusbio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CyrusBiotechnology
- group: other
  title: ''
  type: Platform
  url: https://cyrusbio.com/platform/
created: '2026-07-17'
description: Cyrus Biotechnology is a Seattle-based protein-design and drug-discovery company building novel biologics for serious unmet medical needs by re-engineering existing proteins with a tight loop between computational modeling and lab testing. Its flagship product, Cyrus Bench, is a cloud-based protein modeling and structure-prediction platform that packages the Rosetta software suite (alongside deep-learning tools such as AlphaFold, OpenFold, RoseTTAFold and ProteinMPNN) behind a browser-based interface for homology modeling, protein/protein and enzyme/ligand interface design, protein stabilization, protein/ligand and protein/protein docking, and X-ray molecular replacement. Cyrus Bench is delivered as a hosted web application with user documentation rather than a public developer REST API; the company is backed by Trinity Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyrus-biotechnology.png
layout: provider
modified: '2026-07-18'
name: Cyrus Biotechnology
nav: Providers
network: true
overview: 'Cyrus Biotechnology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Protein Engineering, Drug Discovery, and Structural Biology.


  Cyrus Biotechnology''s developer surface includes documentation and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.4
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
screenshot: https://apis.io/screenshots/cyrus-biotechnology/cyrus-biotechnology-2026-07-25T211059.png
security:
- kind: domain-security
  name: Cyrus Biotechnology Domain Security
  slug: cyrus-biotechnology-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cyrus-biotechnology
tags:
- Company
- Biotechnology
- Protein Engineering
- Drug Discovery
- Structural Biology
- Protein Design
- Molecular Modeling
- Bioinformatics
- Software-as-a-Service
website: https://cyrusbio.com
---
