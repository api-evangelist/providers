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
api_count: 1
apis:
- description: Instagrid provides portable power solutions; the API documentation is available at the US site.
  name: Instagrid API
  slug: instagrid-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/instagrid/hosts/instagrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instagrid-hosts.yml
- group: other
  href: https://artifacts.apis.io/instagrid/vendors/instagrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instagrid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instagrid.com/us/terms-and-conditions-of-sale_02_25
- group: company
  title: ''
  type: Newsroom
  url: https://instagrid.com/us/news
- group: auth
  href: https://artifacts.apis.io/instagrid/security/instagrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instagrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instagrid.com
- group: docs
  title: ''
  type: Documentation
  url: https://instagrid.com/us
- group: operate
  title: ''
  type: Support
  url: https://instagrid.com/us/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instagrid.com/us/data-protection-declaration
coverage:
  checked: '2026-12-04'
  detail: The provider's documentation site renders HTML without exposing an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://instagrid.com/us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Instagrid GmbH provides portable, silent, zero‑emission power solutions for professional and industrial use. Their flagship Instagrid GO delivers high‑performance, clean energy for construction sites, emergency services, film‑media production, and other mobile operations, eliminating the need for noisy diesel generators. The company emphasizes sustainability, low operating costs, and reliable on‑demand power for teams that require mobility and uptime.
image: https://images.ctfassets.net/13jsp1mdo5j2/4PeWyI0cD47dUQEffNB2Tu/f92aac61d08b6f9fe81b8982c6a5339b/share.webp
layout: provider
modified: '2026-12-04'
name: Instagrid
nav: Providers
network: true
overview: 'Instagrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Portable Power, Zero Emission, Construction, and Emergency Services.


  Instagrid''s developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instagrid/instagrid-2026-12-08T220807.png
security:
- kind: domain-security
  name: Instagrid Domain Security
  slug: instagrid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: instagrid
tags:
- Company
- Portable Power
- Zero Emission
- Construction
- Emergency Services
website: https://instagrid.com
---
