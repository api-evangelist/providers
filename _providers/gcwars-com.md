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
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/gcwars-com/hosts/gcwars-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gcwars-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gcwars-com/vendors/gcwars-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gcwars-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://gcwars.com/blog/
- group: auth
  href: https://artifacts.apis.io/gcwars-com/security/gcwars-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gcwars-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gcwars.com/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://gcwars.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Gulf Coast Wellness operates a wellness spa in Gulf Shores, Alabama, offering services such as float therapy, infrared sauna, cold plunge, red light therapy, and more. The spa provides live availability booking for its facilities, aiming to help guests recover, recharge, and achieve their best health. This description reflects the publicly available information from the company’s website.
image: https://gcwars.com/images/hero-sunset.jpg
layout: provider
modified: '2026-11-09'
name: Gulf Coast Wellness
nav: Providers
network: true
overview: 'Gulf Coast Wellness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wellness, Spa, Health, Gulf Coast, and Alabama.


  Gulf Coast Wellness'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gcwars-com/gcwars-com-2026-12-08T211454.png
security:
- kind: domain-security
  name: Gulf Coast Wellness Domain Security
  slug: gcwars-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gcwars-com
tags:
- Wellness
- Spa
- Health
- Gulf Coast
- Alabama
website: https://gcwars.com/
---
