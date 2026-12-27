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
  href: https://artifacts.apis.io/redoubt-insurance/hosts/redoubt-insurance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redoubt-insurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/redoubt-insurance/vendors/redoubt-insurance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redoubt-insurance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/redoubt-insurance/security/redoubt-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redoubt-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redoubt.insure
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redoubt-insurance
coverage:
  checked: '2026-12-23'
  detail: Redoubt is a Utah commercial insurance agency whose www.redoubt.insure site (195 sitemap URLs) is coverage, certificate and DOPL guidance pages with no developer, API or docs section, and /api, /developers, /docs and api.redoubt.insure contract paths all miss.
  evidence:
  - status: 200
    url: https://www.redoubt.insure
  - status: 200
    url: https://www.redoubt.insure/sitemap.xml
  - status: 404
    url: https://www.redoubt.insure/developers
  - status: 404
    url: https://www.redoubt.insure/api
  - status: 404
    url: https://www.redoubt.insure/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Redoubt (Redoubt Corp, listed in the catalog as Redoubt Insurance) is a Y Combinator-backed, Utah-based independent commercial insurance agency serving contractors, trucking businesses and small business owners. It helps place general liability, commercial auto, cargo and equipment, and workers compensation coverage across carrier and wholesaler relationships, and handles certificates of insurance, filings such as BMC-91 and Utah DOPL requirements, and renewals. It publishes no public API or developer program.
image: https://www.redoubt.insure/og/og-default.png
layout: provider
modified: '2026-12-23'
name: Redoubt
nav: Providers
network: true
overview: Redoubt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Commercial Insurance, Insurance Agency, and Small Business.
random_paper: 10
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redoubt Domain Security
  slug: redoubt-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redoubt-insurance
tags:
- Company
- Insurance
- Commercial Insurance
- Insurance Agency
- Small Business
- Trucking
- Contractors
website: https://www.redoubt.insure
---
