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
  href: https://artifacts.apis.io/amber-bio/security/amber-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amber-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amber.bio/
- group: company
  title: ''
  type: Careers
  url: https://www.amber.bio/careers
- group: company
  title: ''
  type: News
  url: https://www.amber.bio/#news
- group: other
  title: ''
  type: Team
  url: https://www.amber.bio/#team
created: '2026-07-17'
description: Amber Bio is a San Francisco biotechnology company developing an RNA-based gene-editing platform capable of making multi-kilobase edits — rewriting thousands of bases on a single RNA strand in one step — to reach previously undruggable patient populations. Because edited RNA eventually degrades in the body, the approach is designed to be safer and reversible compared with permanent DNA editing. The platform pairs multi-kilobase RNA writing with AI foundation models to target diverse pathogenic variants across patients with a single product, initially focused on ophthalmology and central nervous system diseases. Founded by CRISPR-field researchers from the Broad Institute and UC Berkeley (co-founder and CTO Basem Al-Shayeb, advised by Nobel Laureate Jennifer Doudna), Amber Bio launched in 2023 with a $26M seed round co-led by Playground Global and Andreessen Horowitz. It has no public developer API; this API Evangelist profile tracks the company as a portfolio lead.
image: https://cdn.prod.website-files.com/6245f65e49aca16254e8bad8/624dc97fcb2b8c6590085e6f_OPG.png
layout: provider
modified: '2026-07-17'
name: Amber Bio
nav: Providers
network: true
overview: 'Amber Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineered Biology, RNA Editing, Gene Editing, and Genetic Medicine.


  Amber Bio''s developer surface includes product news and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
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
    developer_ergonomics: 0.0
    discoverability: 49.1
    operational_transparency: 0.0
  previous_composite: 3.0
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
screenshot: https://apis.io/screenshots/amber-bio/amber-bio-2026-07-25T200020.png
security:
- kind: domain-security
  name: Amber Bio Domain Security
  slug: amber-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amber-bio
tags:
- Company
- Engineered Biology
- RNA Editing
- Gene Editing
- Genetic Medicine
- Biotechnology
- CRISPR
- Therapeutics
website: https://www.amber.bio/
---
