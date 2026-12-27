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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inshur.com/en-gb/terms-and-conditions?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inshur.com/en-gb/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://inshur.com/news
- group: company
  title: ''
  type: Blog
  url: https://inshur.com/en-gb/blog
- group: other
  href: https://artifacts.apis.io/inshurinc/hosts/inshurinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inshurinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/inshurinc/vendors/inshurinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inshurinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inshurinc/security/inshurinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inshurinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inshur.com
coverage:
  detail: API host https://api.inshur.com returns 404 for common OpenAPI spec URLs, and no documentation host is identified.
  evidence:
  - status: 404
    url: https://api.inshur.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: INSHUR provides simple, flexible, and reliable commercial vehicle insurance for drivers and businesses in the United States, United Kingdom, and the Netherlands. The company operates under the trading name INSHUR and is a regulated insurance distributor and credit broker, offering tailored policies through a digital platform. It emphasizes fast quotes, easy policy management, and dedicated support for commercial auto fleets.
layout: provider
modified: '2026-12-04'
name: INSHUR
nav: Providers
network: true
overview: 'INSHUR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Commercial Vehicle, Fintech, and Company.


  INSHUR''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 7.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inshurinc/inshurinc-2026-12-08T220711.png
security:
- kind: domain-security
  name: INSHUR Domain Security
  slug: inshurinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inshurinc
tags:
- Insurance
- Commercial Vehicle
- Fintech
- Company
website: https://inshur.com
---
