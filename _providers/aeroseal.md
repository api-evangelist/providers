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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aeroseal/security/aeroseal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeroseal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aeroseal.com/
- group: company
  title: ''
  type: Blog
  url: https://aeroseal.com/blog/
- group: company
  title: ''
  type: BlogFeeds
  url: https://aeroseal.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://support.aeroseal.com/
- group: start
  title: ''
  type: Login
  url: https://aeroseal.com/dealer-login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aeroseal.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://aeroseal.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aeroseal-llc
- group: agent
  href: https://artifacts.apis.io/aeroseal/llms/aeroseal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeroseal-llms.txt
- group: other
  href: https://artifacts.apis.io/aeroseal/privacy/aeroseal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeroseal-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Aeroseal sells computer-controlled duct/envelope sealing equipment and dealer software, not APIs — its live application backend at api.aeroseal.com answers the plain-text body "live (2.44)" at the root but returns 404 on every discovery path (/openapi.json, /swagger.json, /graphql, /api-docs, /docs, /.well-known/*), no developer/docs/portal subdomain resolves, no package exists on npm or PyPI, and the Aeroseal-LLC GitHub org has zero public repositories.
  evidence:
  - status: 200
    url: https://api.aeroseal.com/
  - status: 404
    url: https://api.aeroseal.com/openapi.json
  - status: 404
    url: https://api.aeroseal.com/graphql
  - status: 404
    url: https://aeroseal.com/llms.txt
  - status: 404
    url: https://aeroseal.com/.well-known/agent-card.json
  - status: 403
    url: https://aeroseal.com/
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Aeroseal is a building-envelope and duct air-sealing technology company headquartered in Miamisburg, Ohio. Its patented aerosol sealing process — developed by Dr. Mark Modera under U.S. Department of Energy research at Lawrence Berkeley National Laboratory beginning in 1993 and commercialized as Aeroseal in 2010 — injects a fog of non-toxic sealant particles into a pressurized duct system or building envelope, where the particles collect at the edges of leaks and seal them from the inside. The company sells computer-controlled sealing equipment and software to a dealer network under the HomeSeal Connect and AeroBarrier Connect product lines; the on-machine software measures leakage in real time and issues a certificate of completion showing before-and-after leakage rates. Aeroseal reports operations in 27 countries and all 50 U.S. states, and has raised roughly $119M across three rounds, including a $67M Series B in July 2023 backed by Breakthrough Energy Ventures, Climate
  Investment and OGCI. It is an equipment, materials and contractor-software business rather than a developer platform: it publishes no public API, developer portal, SDK or machine-readable specification.'
image: https://aeroseal.co.uk/wp-content/uploads/2025/10/Aeroseal-Logo-WhiteText.png
layout: provider
modified: '2026-08-06'
name: Aeroseal
nav: Providers
network: true
overview: 'Aeroseal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy Efficiency, Climate Technology, HVAC, and Building Envelope.


  Aeroseal''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeroseal/aeroseal-2026-08-07T161005.png
security:
- kind: domain-security
  name: Aeroseal Domain Security
  slug: aeroseal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: aeroseal
tags:
- Company
- Energy Efficiency
- Climate Technology
- HVAC
- Building Envelope
- Duct Sealing
- Indoor Air Quality
- Building Performance
- Construction Technology
website: https://aeroseal.com/
---
