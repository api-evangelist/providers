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
  href: https://artifacts.apis.io/andrena/hosts/andrena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/andrena-hosts.yml
- group: other
  href: https://artifacts.apis.io/andrena/vendors/andrena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/andrena-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://andrena.com/account/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.andrena.com/
- group: auth
  href: https://artifacts.apis.io/andrena/security/andrena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andrena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andrena.com
- group: docs
  title: ''
  type: Documentation
  url: https://andrena.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andrena.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andrena.com/privacypolicy/
- group: operate
  title: ''
  type: Support
  url: https://andrena.com/contact/
- group: commercial
  href: https://artifacts.apis.io/andrena/terms/andrena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/andrena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/andrena/privacy/andrena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andrena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/andrena/eligibility/andrena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/andrena-eligibility.yml
coverage:
  checked: 2026-09-24
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on api.andrena.com or dev.andrena.com.
  evidence:
  - status: 404
    url: https://dev.andrena.com/openapi.json
  - status: 404
    url: https://dev.andrena.com/swagger.json
  - status: 0
    url: https://api.andrena.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-24'
description: Andrena provides high-speed wireless internet service to multi-tenant buildings, businesses, and households at affordable rates. Founded to make internet accessible for everyone, Andrena offers plans up to 1 Gbps with simple sign‑up, no installation delays, and a focus on customer experience. The company emphasizes data privacy, network management policies, and community support, aiming to deliver reliable connectivity across residential and commercial properties.
layout: provider
modified: '2026-09-24'
name: Andrena
nav: Providers
network: true
overview: 'Andrena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet, Wireless, Broadband, and Residential.


  Andrena''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andrena/andrena-2026-10-11T094026.png
security:
- kind: domain-security
  name: Andrena Domain Security
  slug: andrena-domain-security
  summary_line: TLSv1.3 · DMARC
slug: andrena
tags:
- Company
- Internet
- Wireless
- Broadband
- Residential
- Business
website: https://andrena.com
---
