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
api_count: 1
apis:
- description: API reference discovered via the provider's website, but no machine‑readable contract was found.
  name: Green Sky Labs API
  slug: green-sky-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/greenskylabs/hosts/greenskylabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenskylabs-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greenskylabs.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greenskylabs.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.greenskylabs.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.greenskylabs.com/login/
- group: company
  title: ''
  type: Blog
  url: https://www.greenskylabs.com/blog/
- group: auth
  href: https://artifacts.apis.io/greenskylabs/security/greenskylabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenskylabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greenskylabs.com
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.greenskylabs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Green Sky Labs, founded in 2014, develops disruptive biotech technologies and commercializes them through subsidiaries such as My Next Health, GNQ Insilico, Nectar Health Sciences, and Kalmex. The company focuses on genomics-driven digital therapeutics, AI-driven drug discovery, high-purity cannabinoid extraction, and membrane-based technologies, aiming to advance precision medicine and innovative health solutions.
layout: provider
modified: '2026-12-02'
name: Green Sky Labs
nav: Providers
network: true
overview: 'Green Sky Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Health Tech, Digital Therapeutics, Artificial Intelligence, and Cannabis.


  Green Sky Labs'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenskylabs/greenskylabs-2026-12-08T213251.png
security:
- kind: domain-security
  name: Green Sky Labs Domain Security
  slug: greenskylabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greenskylabs
tags:
- Biotechnology
- Health Tech
- Digital Therapeutics
- Artificial Intelligence
- Cannabis
website: https://www.greenskylabs.com
---
