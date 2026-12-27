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
  href: https://artifacts.apis.io/accelercomm/security/accelercomm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accelercomm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.accelercomm.com/
- group: other
  title: ''
  type: Solutions
  url: https://www.accelercomm.com/solutions
- group: other
  title: ''
  type: UseCases
  url: https://www.accelercomm.com/markets
- group: company
  title: ''
  type: Blog
  url: https://www.accelercomm.com/insights
- group: company
  title: ''
  type: About
  url: https://www.accelercomm.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.accelercomm.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.accelercomm.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AccelerComm
- group: agent
  href: https://artifacts.apis.io/accelercomm/llms/accelercomm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accelercomm-llms.txt
coverage:
  checked: '2026-09-06'
  detail: AccelerComm licenses 5G physical-layer silicon IP — LDPC/Polar channel-coding cores and the LEOphy NTN High-PHY modem — which customers integrate over AXI hardware interfaces rather than over a network, and the company's own /llms.txt enumerates its entire site (solutions, markets, insights, resources, about-us, careers, contact) with no developer, API or docs entry; api./docs./developer.accelercomm.com do not resolve, its GitHub organisation carries zero public repositories, and no package exists on npm, PyPI, RubyGems or crates.io. Every HTML page on www.accelercomm.com sits behind a Cloudflare managed challenge, so the finding rests on the machine-readable and third-party surfaces listed below rather than on the marketing pages.
  evidence:
  - status: 200
    url: https://www.accelercomm.com/llms.txt
  - status: 403
    url: https://www.accelercomm.com/openapi.json
  - status: 404
    url: https://www.accelercomm.com/.well-known/agent-card.json
  - status: 404
    url: https://www.accelercomm.com/.well-known/api-catalog
  - status: 200
    url: https://api.github.com/orgs/accelercomm
  - status: 404
    url: https://pypi.org/pypi/accelercomm/json
  - status: 0
    url: https://api.accelercomm.com/
  reason: no-developer-program
  state: none
created: '2026-09-06'
description: 'AccelerComm Limited is a British semiconductor and wireless physical-layer IP company headquartered at Southampton Science Park, spun out of the University of Southampton in 2016 by Professor Rob Maunder. It designs and licenses channel-coding (forward error correction) intellectual property — LDPC and Polar encoders/decoders, CRC acceleration, rate matching, soft-decision demodulation, channel estimation and equalisation — delivered as RTL/FPGA IP cores, optimised software libraries and hardware-acceleration architectures for 5G NR and 4G LTE baseband. Its LEOphy product is a complete Split-6 RU High-PHY layer 1 modem for low-earth-orbit 5G Non-Terrestrial Network satellite payloads, and the company was selected for the Airbus UpNext SpaceRAN software-defined-satellite demonstrator. AccelerComm raised £21.5m in growth funding, counts IP Group among its investors, and holds more than 56 granted international patents. Its products are integrated by silicon and RAN vendors over
  hardware interfaces such as AXI rather than over the network: AccelerComm publishes no public API, developer portal, SDK or machine-readable contract, and its GitHub organisation carries no public repositories. The one machine-readable document it does serve is an /llms.txt at the root of its marketing site.'
image: https://avatars.githubusercontent.com/u/26278252?v=4
layout: provider
modified: '2026-09-06'
name: AccelerComm
nav: Providers
network: true
overview: 'AccelerComm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Semiconductor IP, Telecommunications, and Wireless.


  AccelerComm''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accelercomm/accelercomm-2026-10-11T092519.png
security:
- kind: domain-security
  name: AccelerComm Domain Security
  slug: accelercomm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: accelercomm
tags:
- Company
- Semiconductors
- Semiconductor IP
- Telecommunications
- Wireless
- 5G
- Non-Terrestrial Network
- Satellite Communications
- Channel Coding
- Forward Error Correction
- Physical Layer
- Radio Access Networks
- FPGA
- United Kingdom
website: https://www.accelercomm.com/
---
