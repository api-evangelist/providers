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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/entactbio/security/entactbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entactbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entactbio.com/
- group: company
  title: ''
  type: About
  url: https://entactbio.com/science/
- group: other
  title: ''
  type: Team
  url: https://entactbio.com/team/
- group: company
  title: ''
  type: News
  url: https://entactbio.com/news-publications/
- group: company
  title: ''
  type: Careers
  url: https://entactbio.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://entactbio.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/entact-bio
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/entact-bio
- group: agent
  href: https://artifacts.apis.io/entactbio/llms/entactbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entactbio-llms.txt
created: '2026-08-12'
description: 'Entact Bio is a preclinical-stage biotechnology company based in Watertown, Massachusetts, developing a new class of small-molecule precision medicines called Enhancement-Targeting Chimeric (ENTAC) molecules. Where targeted protein degradation removes disease-causing proteins, Entact Bio works in the opposite direction: its ENTAC molecules recruit deubiquitinases (DUBs) to strip ubiquitin chains from beneficial proteins in order to extend their half-life, relocate them, or otherwise restore their function. The company''s proprietary Encompass platform combines biological, chemical, and computational tools to identify disease targets amenable to protein enhancement across oncology, autoimmune disease, and rare genetic disorders. Entact Bio launched in December 2022 with an $81 million Series A co-led by Qiming Venture Partners USA and venBio Partners, with participation from Abingworth, Brandon Capital, and others. It is a therapeutics research organization and publishes no
  public developer program, API, or machine-readable API artifacts.'
layout: provider
modified: '2026-08-12'
name: Entact Bio
nav: Providers
network: true
overview: 'Entact Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Life Sciences.


  Entact Bio''s developer surface includes product news and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 6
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
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/entactbio/entactbio-2026-09-02T145405.png
security:
- kind: domain-security
  name: Entact Bio Domain Security
  slug: entactbio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: entactbio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Life Sciences
- Targeted Protein Degradation
- Preclinical
website: https://entactbio.com/
---
