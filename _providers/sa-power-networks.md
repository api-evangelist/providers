---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sa-power-networks/security/sa-power-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sa-power-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sapowernetworks.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sa-power-networks
- group: company
  title: ''
  type: About
  url: https://www.sapowernetworks.com.au/about-us/our-role/
- group: start
  title: ''
  type: Industry
  url: https://www.sapowernetworks.com.au/industry/
- group: company
  title: ''
  type: Blog
  url: https://www.sapowernetworks.com.au/industry/industry-news/
- group: build
  title: ''
  type: ResourceLibrary
  url: https://www.sapowernetworks.com.au/resource-library/
- group: start
  title: ''
  type: Portal
  url: https://dapr.sapowernetworks.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sapowernetworks.com.au/industry/access-your-clients-meter-data/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sapowernetworks.com.au/industry/flexible-exports/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sapowernetworks.com.au/industry/relevant-agent/
- group: other
  title: ''
  type: Data
  url: https://www.sapowernetworks.com.au/industry/annual-network-plans/
- group: other
  title: ''
  type: Data
  url: https://www.sapowernetworks.com.au/data/324688/2024-2025-zone-substation-data/
- group: start
  title: Industry Portal (network access permits, customer enquiries, embedded generation)
  type: Portal
  url: https://www.sapowernetworks.com.au/industry/portal/
- group: operate
  title: ''
  type: Support
  url: https://www.sapowernetworks.com.au/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sapowernetworks.com.au/policies/privacy-policy/
- group: commercial
  title: Website disclaimer and copyright terms
  type: TermsOfService
  url: https://www.sapowernetworks.com.au/policies/disclaimer/
- group: agent
  href: https://artifacts.apis.io/sa-power-networks/well-known/sa-power-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sa-power-networks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sa-power-networks/authentication/sa-power-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sa-power-networks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sa-power-networks/scopes/sa-power-networks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sa-power-networks-scopes.yml
- group: design
  href: https://artifacts.apis.io/sa-power-networks/conformance/sa-power-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sa-power-networks-conformance.yml
- group: design
  href: https://artifacts.apis.io/sa-power-networks/lifecycle/sa-power-networks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sa-power-networks-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/sa-power-networks/llms/sa-power-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sa-power-networks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sa-power-networks/terms/sa-power-networks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sa-power-networks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sa-power-networks/privacy/sa-power-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sa-power-networks-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sa-power-networks/data-license/sa-power-networks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sa-power-networks-data-license.yml
created: '2026-07-27'
description: 'SA Power Networks is South Australia''s sole electricity distributor — the poles-and-wires DNSP that builds, maintains and upgrades the network delivering power to around 900,000 homes and businesses, and the operator of the state''s Flexible Exports dynamic solar export scheme. It sits between the transmission network and the retailers, holding meter data, network capacity data and DER connection data but selling nothing to consumers directly. Its API posture is empty by design: Australia''s Consumer Data Right was extended to energy and is live, but the designation names electricity retailers as primary data holders and AEMO as the secondary data holder — distributors are not designated, and SA Power Networks does not appear among the 84 brands on the live CDR energy register. There is no developer portal, no documented API, and no machine-readable contract of any kind. Third parties reach a customer''s meter data only by registering as an Authorised Representative and logging
  into a web portal; network capacity is a registration-gated map viewer; the genuinely open surface is bulk file downloads (zone substation data, the Distribution Annual Planning Report, the embedded generation register) that anyone can pull anonymously but that carry a redistribution restriction rather than an open licence.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-27'
name: SA Power Networks
nav: Providers
network: true
overview: 'SA Power Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Australia, Utilities, Electricity, and Grid.


  SA Power Networks'' developer surface includes engineering blog, developer portal, documentation, support, authentication, and 21 more developer resources.'
random_paper: 32
scopes:
- name: SA Power Networks Scopes
  scope_count: 36
  slug: sa-power-networks-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.2
      score: 24.5
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 22.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sa-power-networks/sa-power-networks-2026-09-02T154238.png
security:
- kind: authentication
  name: SA Power Networks Authentication
  slug: sa-power-networks-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: SA Power Networks Domain Security
  slug: sa-power-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sa-power-networks
tags:
- Energy
- Australia
- Utilities
- Electricity
- Grid
- Distribution Network
- Smart Metering
- Solar
- DER
- Open Data
website: https://www.sapowernetworks.com.au/
---
