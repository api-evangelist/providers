---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/revoy/hosts/revoy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revoy-hosts.yml
- group: other
  href: https://artifacts.apis.io/revoy/vendors/revoy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revoy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/revoy/security/revoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revoy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revoy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revoy.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.revoy.com/contact-sales
coverage:
  checked: '2026-12-23'
  detail: Revoy is an electric freight carrier whose Webflow site (www.revoy.com) offers only a Contact Sales form, careers and a privacy policy, with no docs, sitemap or developer pages, and api/docs/developers subdomains do not resolve.
  evidence:
  - status: 200
    url: https://www.revoy.com
  - status: 200
    url: https://www.revoy.com/contact-sales
  - status: 404
    url: https://www.revoy.com/sitemap.xml
  - status: 404
    url: https://www.revoy.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Revoy is a Y Combinator-backed electric freight company based in the Pacific Northwest. Its site describes it as hauling Pacific Northwest freight with a 95% electrified fleet and invites shippers to contact sales to leverage that fleet; it publishes no public API, developer portal or machine-readable contract.
image: https://cdn.prod.website-files.com/6a3dac7c6b1bbf7f79cad5bb/6a3db1ec77d107b3d18f5e52_revoy-og-card.png
layout: provider
modified: '2026-12-23'
name: Revoy
nav: Providers
network: true
overview: 'Revoy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Freight, Logistics, and Trucking.


  Revoy''s developer surface includes support and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.25
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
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
  name: Revoy Domain Security
  slug: revoy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revoy
tags:
- Company
- Electric Vehicles
- Freight
- Logistics
- Trucking
- Transportation
website: https://www.revoy.com
---
