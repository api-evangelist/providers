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
  href: https://artifacts.apis.io/rezi/hosts/rezi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rezi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rezi/security/rezi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezi-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: REZI shut down in 2024 and both its domains, rentrezi.com and rezi.co, now resolve to no web host (authoritative Route 53 zone answers NOERROR with no A record, only Outlook MX), so no site, docs or API remains to read.
  evidence:
  - status: no-answer (DNS NODATA, no A record)
    url: https://www.rentrezi.com
  - status: NOERROR, no A record; SOA ns-1875.awsdns-42.co.uk; MX rentrezi-com.mail.protection.outlook.com
    url: dns:rentrezi.com
  - status: no-answer (DNS NODATA, no A record)
    url: https://rezi.co
  - status: 200
    url: http://web.archive.org/web/20240306040555/https://www.rentrezi.com/
  reason: defunct
  state: none
created: '2026-12-23'
description: 'REZI was a New York-based real estate technology company (Y Combinator Winter 2017) that ran a fully remote, automated marketplace for long-term apartment rentals: it leased vacant units from landlords, paid them rent upfront, and let tenants rent apartments online. Trade press reported in April 2024 that REZI ran out of money and shut down; its websites rentrezi.com and rezi.co no longer serve any web content. No public developer program or API was ever published.'
layout: provider
modified: '2026-12-23'
name: REZI
nav: Providers
network: true
overview: REZI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Real Estate, PropTech, and Rentals.
random_paper: 2
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: REZI Domain Security
  slug: rezi-domain-security
  summary_line: no transport/DNS hardening detected
slug: rezi
tags:
- Company
- Defunct
- Real Estate
- PropTech
- Rentals
- Marketplace
---
