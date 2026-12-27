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
  type: BlogRSS
  url: https://www.kytopen.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.kytopen.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kytopen.com/news
- group: operate
  title: ''
  type: Support
  url: https://kytopen.atlassian.net/servicedesk/customer/portal/5
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kytopen
- group: auth
  href: https://artifacts.apis.io/kytopen/security/kytopen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kytopen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kytopen/llms/kytopen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kytopen-llms.txt
coverage:
  checked: '2026-08-23'
  detail: Kytopen sells Flowfect benchtop transfection instruments and consumables to biopharma labs - the product is laboratory hardware, its HubSpot marketing site has no developer section, its GitHub org has zero public repositories, and the only cloud data surface around Flowfect is Ganymede Bio's platform under Ganymede's own contract.
  evidence:
  - status: 404
    url: https://www.kytopen.com/openapi.json
  - status: 404
    url: https://www.kytopen.com/.well-known/agent-card.json
  - status: 404
    url: https://www.kytopen.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/kytopen
  - status: 200
    url: https://www.kytopen.com/products
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Kytopen Corp. is a Cambridge, Massachusetts life-sciences instrument company, spun out of MIT, that builds non-viral, continuous-flow cellular engineering hardware for cell and gene therapy discovery and manufacturing. Its Flowfect technology combines continuous fluid flow with electric fields to deliver mRNA, DNA and CRISPR payloads into cells, and is sold as two benchtop platforms: Flowfect Discover, an automated small-volume system that runs up to 96 high-throughput transfections in about ten minutes, and Flowfect TX, a closed-system instrument that processes 10-50 million cells per mL at 25-50 mL per minute for GMP-scale manufacturing. The company sells laboratory instruments and consumables to biopharma and CDMO customers through a quote and technology-access motion; it publishes no developer program, no public API, and no machine-readable API contract of any kind. Instrument data integration for Flowfect customers is delivered by a third party, Ganymede Bio, under its
  own platform and its own contract - that surface belongs to Ganymede, not to Kytopen.'
image: https://www.kytopen.com/hs-fs/hubfs/raw_assets/public/Kytopen_December_2021/images/logo_300-1.png
layout: provider
modified: '2026-10-06'
name: Kytopen
nav: Providers
network: true
overview: 'Kytopen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Cell Therapy, and Gene Delivery.


  Kytopen''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.0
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
screenshot: https://apis.io/screenshots/kytopen/kytopen-2026-09-02T150202.png
security:
- kind: domain-security
  name: Kytopen Domain Security
  slug: kytopen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kytopen
tags:
- Company
- Biotechnology
- Life Sciences
- Cell Therapy
- Gene Delivery
- Genome Engineering
- Laboratory Instruments
- Manufacturing
website: https://www.kytopen.com/
---
