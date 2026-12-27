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
  href: https://artifacts.apis.io/cullgen/security/cullgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cullgen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cullgen/llms/cullgen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cullgen-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.cullgen.com/
- group: company
  title: ''
  type: About
  url: https://www.cullgen.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.cullgen.com/news-press-releases
- group: operate
  title: ''
  type: Contact
  url: https://www.cullgen.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.cullgen.com/careers-1
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cullgen
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CullgenInc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cullgen_stock/
created: '2026-08-04'
description: 'Cullgen Inc. is a clinical-stage biopharmaceutical company headquartered in San Diego, California, founded in 2018 and focused on first-in-class targeted protein degradation medicines. Its proprietary uSMITE (ubiquitin-mediated, small molecule-induced target elimination) platform harnesses the body''s own ubiquitin-proteasome system to selectively degrade disease-causing intracellular proteins, including targets considered undruggable by conventional small molecules, and the company extends that chemistry into degrader-antibody conjugates (DACs). Its lead TRK degrader program has entered Phase 1 clinical dosing, and the company has partnered with Astellas and taken investment from AstraZeneca. Gyre Therapeutics completed an all-stock acquisition of Cullgen valued at approximately $300 million on 4 May 2026. Cullgen publishes a corporate marketing website only: profiling on 2026-08-04 found no developer portal, documentation, machine-readable API contract, package registry presence,
  or public code repositories.'
image: https://images.squarespace-cdn.com/content/64fa49d6dc6a8807524aa6c6/6a0a0ac8-3bf2-40b4-9f81-547d92175843/cullgen+logo+with+drop+shadow+more+blurry.png?format=1500w&content-type=image%2Fpng
layout: provider
modified: '2026-08-04'
name: Cullgen
nav: Providers
network: true
overview: 'Cullgen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.


  Cullgen''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cullgen/cullgen-2026-08-07T163948.png
security:
- kind: domain-security
  name: Cullgen Domain Security
  slug: cullgen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cullgen
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Targeted Protein Degradation
- Oncology
- Clinical Stage
website: https://www.cullgen.com/
---
