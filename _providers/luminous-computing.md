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
  href: https://artifacts.apis.io/luminous-computing/security/luminous-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminous-computing-domain-security.yml
- group: design
  href: https://artifacts.apis.io/luminous-computing/conformance/luminous-computing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luminous-computing-conformance.yml
- group: build
  href: https://artifacts.apis.io/luminous-computing/packages/luminous-computing-packages.yml
  title: ''
  type: Packages
  url: packages/luminous-computing-packages.yml
- group: agent
  href: https://artifacts.apis.io/luminous-computing/llms/luminous-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luminous-computing-llms.txt
- group: company
  title: lmns.com - the company's own domain (Squarespace subscription lapsed as of 2026-08-04; serves a "Website Expired" page)
  type: Website
  url: https://lmns.com/
- group: other
  title: Squarespace platform address still serving the Luminous marketing site
  type: Mirror
  url: https://luminous-co.squarespace.com/luminous
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/luminous-computing/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/luminousai
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/luminous-computing
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/luminous-computing-stock
created: '2026-08-04'
description: Luminous Computing (branded simply "Luminous") is a Mountain View, California silicon-photonics company founded in 2018 by Marcus Gomez (CEO), Mitchell Nahmias (CTO) and Michael Gao (chief strategist), building an optical AI supercomputer that replaces electrical interconnect with light to remove the data-movement bottleneck between compute and memory. The architecture derives from Nahmias' neuromorphic-photonics research at Princeton, and the company's stated goal is a photonics-based machine that delivers a step-function gain in AI training and inference throughput while simplifying the programming model. Luminous emerged from stealth in March 2022 with a $105M Series A backed by Bill Gates, Gigafund, 8090 Partners, Neo, Third Kind Venture Capital, Alumni Ventures, Strawberry Creek Ventures, Horsley Bridge and Modern Venture Partners, bringing total disclosed funding to roughly $123-126M across three rounds; silicon-photonics veteran Michael Hochberg (founder of Luxtera, acquired
  by Cisco, and Elenion, acquired by Nokia) joined as president of engineering and operations in 2023. Luminous is a semiconductor and systems company, not a software vendor - it publishes no developer portal, no API documentation, no SDK and no machine-readable API contract of any kind. Its public web presence is a single-page marketing site; as of August 2026 the company's own domain lmns.com returns a Squarespace "Website Expired" page while the underlying site remains reachable at the platform address luminous-co.squarespace.com, and lmns.com DNS is still actively operated (Google Workspace mail, plus Atlassian, Smartsheet and DocuSign domain verifications), indicating a lapsed marketing-site subscription rather than a wound-down company.
image: https://images.squarespace-cdn.com/content/5e0fe731977d182367958f38/1583783373759-LKLMP60XORU67HPM6T3G/logo.jpg
layout: provider
modified: '2026-08-04'
name: Luminous Computing
nav: Providers
network: true
overview: Luminous Computing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Silicon Photonics, Photonic Computing, and Optical Interconnect.
random_paper: 39
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luminous-computing/luminous-computing-2026-10-11T191204.png
security:
- kind: domain-security
  name: Luminous Computing Domain Security
  slug: luminous-computing-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: luminous-computing
tags:
- Company
- Semiconductors
- Silicon Photonics
- Photonic Computing
- Optical Interconnect
- AI Accelerators
- Artificial Intelligence
- High Performance Computing
- Hardware
- Deep Tech
- United States
website: https://lmns.com/
---
