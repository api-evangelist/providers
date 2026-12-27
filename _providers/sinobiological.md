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
  type: Blog
  url: https://www.sinobiological.com/news
- group: company
  title: ''
  type: Website
  url: https://sinobiological.com
- group: auth
  href: https://artifacts.apis.io/sinobiological/security/sinobiological-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinobiological-domain-security.yml
created: '2026-07-17'
description: Sino Biological is a global life-science reagent supplier and contract research organization founded in 2007, headquartered in Beijing, China, with a US subsidiary in Wayne, Pennsylvania and offices across Europe. The company manufactures and sells recombinant proteins, antibodies, ELISA kits, cDNA clones, and other research reagents in-house, and provides contract biologics services (protein production, antibody development, gene synthesis) for academic, biopharmaceutical, and diagnostic customers worldwide. Originally added to the API Evangelist network as a portfolio-company stub of Qiming Venture Partners, this profile was run through the enrichment pipeline; no public developer API, developer portal, or programmatic-access surface was discoverable (the corporate site is bot-protected and returns HTTP 403 to automated clients).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sinobiological.png
layout: provider
modified: '2026-10-06'
name: Sino Biological
nav: Providers
network: true
overview: 'Sino Biological is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Reagents, and Antibodies.


  Sino Biological''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sinobiological/sinobiological-2026-09-02T155620.png
security:
- kind: domain-security
  name: Sino Biological Domain Security
  slug: sinobiological-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: sinobiological
tags:
- Company
- Biotechnology
- Life Sciences
- Reagents
- Antibodies
- Recombinant Proteins
- Contract Research
website: https://sinobiological.com
---
