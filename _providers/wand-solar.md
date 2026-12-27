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
  href: https://artifacts.apis.io/wand-solar/hosts/wand-solar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wand-solar-hosts.yml
- group: other
  href: https://artifacts.apis.io/wand-solar/vendors/wand-solar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wand-solar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wand-solar/security/wand-solar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wand-solar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wandsolar.com
- group: start
  title: ''
  type: Login
  url: https://app.wandsolar.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wandsolar/
coverage:
  checked: '2026-12-24'
  detail: Wand Solar runs only a login-gated tenant/landlord web app at app.wandsolar.com; its Webflow marketing site www.wandsolar.com answers 404 for the root and every path, and no docs host, OpenAPI, package or GitHub repository exists.
  evidence:
  - status: 404
    url: https://www.wandsolar.com
  - status: 200
    url: https://app.wandsolar.com/login
  - status: DNS NXDOMAIN
    url: https://api.wandsolar.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wand Solar is a Tel Aviv-based climate-tech startup (Y Combinator Summer 2022) that enables landlords and income-property owners to generate revenue from rooftop solar by selling solar energy directly to their tenants. It operates a web application at app.wandsolar.com with email and Google sign-in; it publishes no public API, developer documentation or SDKs.
image: https://bookface-images.s3.amazonaws.com/small_logos/d578cfd1e80bacd21b29dac7951d27cd195252dc.png
layout: provider
modified: '2026-12-24'
name: Wand Solar
nav: Providers
network: true
overview: Wand Solar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Power, Real Estate, Climate, and Climate Tech.
random_paper: 16
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wand Solar Domain Security
  slug: wand-solar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wand-solar
tags:
- Company
- Solar Power
- Real Estate
- Climate
- Climate Tech
- Energy
website: https://www.wandsolar.com
---
