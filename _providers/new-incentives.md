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
  href: https://artifacts.apis.io/new-incentives/hosts/new-incentives-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/new-incentives-hosts.yml
- group: other
  href: https://artifacts.apis.io/new-incentives/vendors/new-incentives-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/new-incentives-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newincentives.org/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.newincentives.org/blog
- group: auth
  href: https://artifacts.apis.io/new-incentives/security/new-incentives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-incentives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.newincentives.org
coverage:
  checked: '2026-12-23'
  detail: New Incentives operates a service without a public API surface.
  evidence:
  - status: 200
    url: https://www.newincentives.org
  reason: tenant-only
  state: none
created: '2026-12-23'
description: New Incentives is a U.S.-registered charitable organization that provides cash incentives at government clinics to increase childhood vaccination rates. It raises awareness of vaccination benefits, improves vaccine supply chains, and operates primarily in northern Nigeria, serving infants and disbursing cash transfers after verifying vaccinations.
image: https://cdn.prod.website-files.com/5f7c51bf9fac9b5ed62aa37b/6610007aab3a489025f6148a_Social%20Sharing%20(3).png
layout: provider
modified: '2026-12-23'
name: New Incentives
nav: Providers
network: true
overview: 'New Incentives is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Incentives, Nigeria, and Vaccination.


  New Incentives'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New Incentives Domain Security
  slug: new-incentives-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: new-incentives
tags:
- Company
- Health
- Incentives
- Nigeria
- Vaccination
website: https://www.newincentives.org
---
