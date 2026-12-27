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
  href: https://artifacts.apis.io/hyperlight/security/hyperlight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperlight-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hyperlight/llms/hyperlight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperlight-llms.txt
- group: company
  title: ''
  type: Website
  url: https://hyperlightcorp.com/
- group: company
  title: ''
  type: About
  url: https://hyperlightcorp.com/company
- group: other
  title: ''
  type: Applications
  url: https://hyperlightcorp.com/applications
- group: other
  title: IMDD Tx PICs
  type: Product
  url: https://hyperlightcorp.com/products/imdd-tx-pics
- group: other
  title: DPIQ Tx PICs
  type: Product
  url: https://hyperlightcorp.com/products/dpiq-tx-pics
- group: other
  title: Packaged Modulators
  type: Product
  url: https://hyperlightcorp.com/products/packaged-modulators
- group: other
  title: ''
  type: Custom Development
  url: https://hyperlightcorp.com/custom
- group: other
  title: ''
  type: Patents
  url: https://hyperlightcorp.com/patents
- group: operate
  title: ''
  type: Contact
  url: https://hyperlightcorp.com/contact
- group: company
  title: ''
  type: Careers
  url: https://apply.workable.com/hyperlight/
- group: other
  title: ''
  type: CookiePolicy
  url: https://hyperlightcorp.com/cookie_policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperlight-corporation/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/hyperlight_stock/
coverage:
  checked: '2026-08-22'
  detail: HyperLight makes thin-film lithium niobate photonic chips, not software — hyperlightcorp.com is a nine-page marketing and sales site (company, applications, custom, three product pages, patents, contact, shopping cart) where /openapi.json, /swagger.json, /api-docs, /docs, /graphql and /llms.txt all return a real 404, every /.well-known/* path returns the same 404 page, and api./docs./developer.hyperlightcorp.com do not resolve in DNS; the only "hyperlight" packages on npm, PyPI and crates.io belong to the unrelated hyperlight-dev sandboxing project.
  evidence:
  - status: 200
    url: https://hyperlightcorp.com/
  - status: 404
    url: https://hyperlightcorp.com/openapi.json
  - status: 404
    url: https://hyperlightcorp.com/api-docs
  - status: 404
    url: https://hyperlightcorp.com/graphql
  - status: 404
    url: https://hyperlightcorp.com/llms.txt
  - status: 404
    url: https://hyperlightcorp.com/.well-known/agent-card.json
  - status: 404
    url: https://hyperlightcorp.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'HyperLight Corporation is a Cambridge, Massachusetts photonics company founded by Mian Zhang out of Harvard University that designs and manufactures thin-film lithium niobate (TFLN) photonic integrated circuits. Its patented TFLN Chiplet platform pairs the electro-optic properties of thin-film lithium niobate with CMOS-like, high-volume wafer fabrication to produce IMDD transmitter PICs at up to 448 Gbps per lane, dual-polarization IQ transmitter PICs for 130/200/260 Gbaud coherent links, and packaged standalone modulators with up to 145 GHz bandwidth, aimed at AI and hyperscale data center interconnect, DCI and telecom transport, test and measurement, and emerging quantum and sensing applications. The company manufactures through tier-1 foundry and OSAT partners including UMC and its compound semiconductor subsidiary Wavetek on 6-inch and 8-inch wafers, is ISO 9001:2015 certified as of September 2025, and raised an $80M Series C led by MediaTek with participation from UMC
  Capital, Jabil, Foxconn, EDBI, CDIB-TEN Capital and the Qatar Investment Authority, following a $37M Series B in September 2024. HyperLight is a semiconductor hardware business: its public site covers company, applications, custom development, three product lines, patents, careers and a sales contact, and it publishes no developer program, API, SDK, webhook surface or machine-readable specification of any kind.'
image: https://hyperlightcorp.com/img/logo.webp
layout: provider
modified: '2026-08-22'
name: HyperLight
nav: Providers
network: true
overview: HyperLight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Integrated Photonics, Semiconductors, and Optical Networking.
random_paper: 8
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.4
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.91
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperlight/hyperlight-2026-09-02T145805.png
security:
- kind: domain-security
  name: HyperLight Domain Security
  slug: hyperlight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hyperlight
tags:
- Company
- Photonics
- Integrated Photonics
- Semiconductors
- Optical Networking
- Data Center
- Telecommunications
- Hardware
- AI Infrastructure
website: https://hyperlightcorp.com/
---
