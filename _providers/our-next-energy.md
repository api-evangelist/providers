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
- group: operate
  title: ''
  type: Support
  url: https://help.one.ai/support/home?logged_out=true
- group: other
  href: https://artifacts.apis.io/our-next-energy/hosts/our-next-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/our-next-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/our-next-energy/vendors/our-next-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/our-next-energy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/our-next-energy/security/our-next-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/our-next-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://one.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://one.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://one.ai/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://one.ai/company
- group: company
  title: ''
  type: Blog
  url: https://one.ai/news
- group: commercial
  href: https://artifacts.apis.io/our-next-energy/terms/our-next-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/our-next-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/our-next-energy/privacy/our-next-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/our-next-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/our-next-energy/eligibility/our-next-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/our-next-energy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/our-next-energy/data-license/our-next-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/our-next-energy-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: The provider's website https://one.ai does not expose any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 404
    url: https://one.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: Our Next Energy is a US‑based manufacturer of lithium‑ion battery systems for grid storage, rail, defense and industrial applications. The company, backed by Coatue and other investors, builds high‑performance LFP cells and modular energy‑storage solutions, emphasizing fast charging, safety, and sustainability. It operates a manufacturing footprint in Michigan and offers a portfolio of products such as the Aries Grid series, targeting utilities and defense customers.
image: https://www.datocms-assets.com/66155/1698886682-dsf0060_v2.jpg?auto=format&fit=max&w=1200
layout: provider
modified: '2026-10-22'
name: Our Next Energy
nav: Providers
network: true
overview: 'Our Next Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Battery, Storage, and Manufacturing.


  Our Next Energy''s developer surface includes support, documentation, engineering blog, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/our-next-energy/our-next-energy-2026-11-03T140803.png
security:
- kind: domain-security
  name: Our Next Energy Domain Security
  slug: our-next-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: our-next-energy
tags:
- Company
- Energy
- Battery
- Storage
- Manufacturing
website: https://one.ai
---
