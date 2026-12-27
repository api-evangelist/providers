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
  href: https://artifacts.apis.io/stoqo/vendors/stoqo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stoqo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stoqo/security/stoqo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stoqo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/stoqo/hosts/stoqo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stoqo-hosts.yml
- group: company
  title: ''
  type: Website
  url: http://www.stoqo.com
coverage:
  checked: '2026-12-23'
  detail: Stoqo shut down in April 2020 and its own domain stoqo.com (and www./api.) now 302-redirects to a HugeDomains domain-for-sale page, so no company-operated host, docs or API remains.
  evidence:
  - status: 302
    url: http://www.stoqo.com
  - status: 302
    url: https://stoqo.com
  - status: 403
    url: https://api.stoqo.com/
  reason: defunct
  state: none
created: '2026-12-23'
description: Stoqo was a Jakarta-based B2B commerce startup founded in 2017 that supplied fresh ingredients and food supplies to restaurants, cafes and other food outlets in Indonesia, backed by Accel, Monk's Hill Ventures and Alpha JWC Ventures. It ceased operations in April 2020 after COVID-19 restaurant closures cut its revenue; its stoqo.com domain now redirects to a domain-marketplace sale listing. No public API, developer program or machine-readable contract was found.
layout: provider
modified: '2026-12-23'
name: Stoqo
nav: Providers
network: true
overview: Stoqo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Commerce, Food Supply, Indonesia, and Defunct.
random_paper: 6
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stoqo Domain Security
  slug: stoqo-domain-security
  summary_line: TLSv1.3
slug: stoqo
tags:
- Company
- B2B Commerce
- Food Supply
- Indonesia
- Defunct
- Procurement
website: http://www.stoqo.com
---
