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
- group: other
  href: https://artifacts.apis.io/prometheusfuels-com/hosts/prometheusfuels-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prometheusfuels-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/prometheusfuels-com/security/prometheusfuels-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prometheusfuels-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prometheusfuels.ai/
- group: company
  title: ''
  type: About
  url: https://prometheusfuels.ai/about/
- group: company
  title: ''
  type: Blog
  url: https://prometheusfuels.ai/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prometheusfuels
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PrometheusFuels
- group: other
  title: ''
  type: X
  url: https://x.com/prometheusfuels
coverage:
  checked: '2026-12-23'
  detail: prometheusfuels.ai (redirect target of www.prometheusfuels.com) is a five-page WordPress marketing site for a direct-air-capture e-fuels producer with no docs, developer, API, pricing or legal pages in its sitemap, and every contract, llms.txt and security.txt probe missed.
  evidence:
  - status: 301
    url: http://www.prometheusfuels.com
  - status: 200
    url: https://prometheusfuels.ai/
  - status: 200
    url: https://prometheusfuels.ai/wp-sitemap.xml
  - status: 404
    url: https://prometheusfuels.ai/llms.txt
  - status: 404
    url: https://prometheusfuels.ai/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Prometheus Fuels is a Y Combinator-backed energy company that stores electricity as liquid fuels: its fully integrated direct air capture and 100% electrochemical process converts atmospheric CO2 and off-grid solar electricity into carbon-neutral methanol, diesel, jet fuel and gasoline, with applications in ultra long duration energy storage (ULDES) for data centers, transportation fuels and containerized on-site fuel production for defense. It is a physical-goods / climate-tech company and publishes no public API, SDK or developer program.'
image: https://prometheusfuels.ai/wp-content/uploads/2026/04/image_prometheuscover2.jpg
layout: provider
modified: '2026-12-23'
name: Prometheus Fuels
nav: Providers
network: true
overview: 'Prometheus Fuels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Climate Tech, Direct Air Capture, and Synthetic Fuels.


  Prometheus Fuels'' developer surface includes engineering blog, YouTube channel, and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prometheus Fuels Domain Security
  slug: prometheusfuels-com-domain-security
  summary_line: TLSv1.3
slug: prometheusfuels-com
tags:
- Company
- Energy
- Climate Tech
- Direct Air Capture
- Synthetic Fuels
- Energy Storage
website: https://prometheusfuels.ai/
---
