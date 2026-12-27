---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  href: https://artifacts.apis.io/nipio/hosts/nipio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nipio-hosts.yml
- group: other
  href: https://artifacts.apis.io/nipio/vendors/nipio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nipio-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pyrou
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cunnie/sslip.io/releases
- group: auth
  href: https://artifacts.apis.io/nipio/security/nipio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nipio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nip.io/
- group: company
  title: ''
  type: Website
  url: https://sslip.io/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cunnie/sslip.io
- group: commercial
  title: ''
  type: License
  url: https://github.com/cunnie/sslip.io/blob/main/LICENSE
- group: build
  href: https://artifacts.apis.io/nipio/packages/nipio-source-repo.json
  title: ''
  type: Packages
  url: packages/nipio-source-repo.json
coverage:
  checked: '2026-12-10'
  detail: No public API documentation or OpenAPI spec found; attempts to fetch common spec URLs on api.nip.io failed.
  evidence:
  - status: failed
    url: https://api.nip.io/openapi.json
  - status: failed
    url: https://api.nip.io/openapi.yaml
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'nip.io and sslip.io are a single wildcard-DNS service that resolves any hostname containing an embedded IP address to that address — 93-184-216-34.nip.io and 93.184.216.34.sslip.io both return 93.184.216.34, with no signup, no configuration and no records to create. It exists so developers can put a real hostname in front of an arbitrary IP for local development, TLS testing, Kubernetes ingress and CI, and it has been in operation for over ten years. The operators state the service answers more than 20,000 queries per second. The DNS server behind it is open source: cunnie/sslip.io, written in Go and licensed Apache-2.0.'
layout: provider
modified: '2026-08-23'
name: nip.io / sslip.io
nav: Providers
network: true
overview: 'nip.io / sslip.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include DNS, wildcard dns, Developer Tools, Infrastructure, and White Label.


  nip.io / sslip.io''s developer surface includes changelog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 19.0
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nipio/nipio-2026-09-02T150755.png
security:
- kind: domain-security
  name: nip.io / sslip.io Domain Security
  slug: nipio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nipio
tags:
- DNS
- wildcard dns
- Developer Tools
- Infrastructure
- White Label
- TLS Certificates
- Docker
website: https://nip.io/
---
