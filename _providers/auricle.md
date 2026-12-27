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
  href: https://artifacts.apis.io/auricle/hosts/auricle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auricle-hosts.yml
- group: other
  href: https://artifacts.apis.io/auricle/vendors/auricle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auricle-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auricle/security/auricle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auricle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auricle.com
coverage:
  checked: '2026-12-09'
  detail: Auricle is a pre-market hearing-implant medical device maker whose only web presence is the single-page auricle.com (sitemap lists just /), with no developer, docs or API host answering (api., docs. and developers.auricle.com return 404).
  evidence:
  - status: 200
    url: https://auricle.com
  - status: 200
    url: https://auricle.com/sitemap.xml
  - status: 404
    url: https://api.auricle.com/
  - status: 404
    url: https://docs.auricle.com/
  - status: 404
    url: https://developers.auricle.com/
  - status: 404
    url: https://auricle.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: Auricle (Hear and Understand) is a San Francisco medical device company, Y Combinator Winter 2021, developing an investigational neurostimulation implant for severe-to-profound high-frequency hearing loss, intended to restore speech understanding while preserving residual natural hearing through a reversible, less invasive surgery than a cochlear implant. It publishes a single-page marketing site and no public API, SDK, developer documentation or machine-readable contract.
image: https://auricle.com/opengraph-image
layout: provider
modified: '2026-12-09'
name: Auricle
nav: Providers
network: true
overview: Auricle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neurotechnology, Health Tech, and Hearing.
random_paper: 21
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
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
  previous_composite: 3.4
  provenance: null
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
security:
- kind: domain-security
  name: Auricle Domain Security
  slug: auricle-domain-security
  summary_line: TLSv1.3 · HSTS
slug: auricle
tags:
- Company
- Medical Devices
- Neurotechnology
- Health Tech
- Hearing
- Healthcare
website: https://auricle.com
---
