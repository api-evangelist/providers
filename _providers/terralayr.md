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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.trlyr.com/insights/
- group: company
  title: ''
  type: Website
  url: https://www.trlyr.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trlyr.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Terralayr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trlyr.com/policies
- group: agent
  href: https://artifacts.apis.io/terralayr/well-known/terralayr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terralayr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/terralayr/authentication/terralayr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terralayr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/terralayr/scopes/terralayr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/terralayr-scopes.yml
- group: design
  href: https://artifacts.apis.io/terralayr/lifecycle/terralayr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terralayr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terralayr/conformance/terralayr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terralayr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/terralayr/security/terralayr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terralayr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/terralayr/llms/terralayr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terralayr-llms.txt
- group: other
  href: https://artifacts.apis.io/terralayr/privacy/terralayr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terralayr-privacy-policy.yml
created: '2026-07-17'
description: terralayr is a German energy-flexibility company that develops, owns and operates utility-scale battery energy storage systems (BESS) and runs LAYR, a cloud platform that aggregates heterogeneous storage assets and makes their flexibility available as bookable capacity to utilities, grid operators, power traders, aggregators and asset owners. The platform lets customers buy and sell dispatchable capacity to balance renewable generation against fluctuating grid demand, with storage bookable via API and no complex hardware onboarding. terralayr is backed by Creandum and Earlybird. Its LAYR product API is B2B/private and publishes no public OpenAPI, SDKs or developer documentation; this profile captures the public well-known discovery, security and operational surface.
image: https://www.trlyr.com/media-kit
layout: provider
modified: '2026-10-06'
name: terralayr
nav: Providers
network: true
overview: 'terralayr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Energy, Battery Energy Storage, and Grid Flexibility.


  terralayr''s developer surface includes engineering blog, authentication, and 11 more developer resources.'
random_paper: 22
scopes:
- name: terralayr Scopes
  scope_count: 2
  slug: terralayr-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 13.2
      score: 23.3
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terralayr/terralayr-2026-09-02T163157.png
security:
- kind: authentication
  name: terralayr Authentication
  slug: terralayr-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: terralayr Domain Security
  slug: terralayr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: terralayr
tags:
- Company
- Climate
- Energy
- Battery Energy Storage
- Grid Flexibility
- Renewable Energy
- Cleantech
- Energy Trading
website: https://www.trlyr.com/
---
