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
api_count: 1
apis:
- description: RESO Web API (OData) and RETS servers delivering NAVICA MLS data conforming to the RESO Data Dictionary to licensed third parties under a board/MLS, office, vendor and SEI agreement with monthly fees.
  name: NAVICA RESO Web API and RETS Data Feeds
  slug: navica-reso-web-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/seisystems/hosts/seisystems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seisystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/seisystems/vendors/seisystems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seisystems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seisystems/security/seisystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seisystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seisystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.seisystems.com/data.html
- group: operate
  title: ''
  type: Support
  url: https://www.seisystems.com/contact.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/systems-engineering-incorporated
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.seisystems.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: 'Systems Engineering, Inc. (SEI) is a US multiple listing service (MLS) software vendor whose NAVICA product line serves REALTOR boards and associations: NAVICA MLS, NAVICA NEXT, Showing Manager, Mobile Plus and Client apps, Association Management System (AMS), STREAMline, Data Share, Tax/public-data and web solutions. For data access SEI operates both RETS and RESO Web API servers that meet RESO compliance requirements including the RESO Data Dictionary (RESO certification record T00000075); access requires an agreement between the board/MLS, the participating office, the third party and SEI, with monthly fees. Partner integrations (dotloop, zipLogix, CRS, Property Panorama) use SSO and per-listing integration. No public API reference, base URL or machine-readable contract is published.'
layout: provider
modified: '2026-10-13'
name: Systems Engineering, Inc. (SEI)
nav: Providers
network: true
overview: 'Systems Engineering, Inc. (SEI) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, MLS, RESO, and RESO Web API.


  Systems Engineering, Inc. (SEI)''s developer surface includes documentation, support, and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seisystems/seisystems-2026-11-03T142956.png
security:
- kind: domain-security
  name: Systems Engineering, Inc. (SEI) Domain Security
  slug: seisystems-domain-security
  summary_line: TLSv1.3
slug: seisystems
tags:
- Company
- Real Estate
- MLS
- RESO
- RESO Web API
- RETS
- Property Data
website: https://www.seisystems.com/
---
