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
- group: agent
  href: https://artifacts.apis.io/seabound/well-known/seabound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seabound-well-known.yml
- group: other
  href: https://artifacts.apis.io/seabound/hosts/seabound-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seabound-hosts.yml
- group: other
  href: https://artifacts.apis.io/seabound/vendors/seabound-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seabound-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.seabound.co/
- group: auth
  href: https://artifacts.apis.io/seabound/security/seabound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seabound-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seabound.co/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.seabound.co/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seabound/
coverage:
  checked: '2026-12-23'
  detail: Seabound sells retrofittable shipboard carbon-capture hardware through sales@seabound.co; its Next.js marketing site links no docs, developer portal, GitHub org or spec, and /docs, /developers, /llms.txt and api.seabound.co contract paths all miss.
  evidence:
  - status: 200
    url: https://www.seabound.co/
  - status: 404
    url: https://www.seabound.co/docs
  - status: 404
    url: https://www.seabound.co/developers
  - status: 404
    url: https://www.seabound.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Seabound is a Y Combinator-backed climate technology company that builds retrofittable onboard carbon capture systems for ships. Its system captures a target rate of a vessel's CO2 emissions and locks them into solid carbonate pebbles that are offloaded at port, with the carbonate recycled for reuse and the CO2 sequestered or sold for fuel production. Seabound sells hardware to shipowners through direct sales and does not publish a public developer API.
image: https://www.seabound.co/config/apple-touch-icon-180.png
layout: provider
modified: '2026-12-23'
name: Seabound
nav: Providers
network: true
overview: Seabound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Capture, Climate Tech, Maritime, and Shipping.
random_paper: 9
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seabound Domain Security
  slug: seabound-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: seabound
tags:
- Company
- Carbon Capture
- Climate Tech
- Maritime
- Shipping
- Decarbonization
website: https://www.seabound.co/
---
