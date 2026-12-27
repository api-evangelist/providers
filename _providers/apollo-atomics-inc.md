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
  href: https://artifacts.apis.io/apollo-atomics-inc/hosts/apollo-atomics-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apollo-atomics-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/apollo-atomics-inc/integrations/apollo-atomics-inc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/apollo-atomics-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apollo-atomics-inc/vendors/apollo-atomics-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/apollo-atomics-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apolloatomics.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apolloatomics.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/apollo-atomics-inc/security/apollo-atomics-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollo-atomics-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apolloatomics.com/
- group: operate
  title: ''
  type: Support
  url: mailto:contact@apolloatomics.com
coverage:
  checked: '2026-12-18'
  detail: Apollo Atomics is a hardware/energy company with no public developer program or API surface.
  evidence:
  - status: 200
    url: https://www.apolloatomics.com/
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Apollo Atomics is a Y Combinator-backed (Spring 2026 / P26) nuclear technology company building compact, power-dense pressurized water reactors for electricity generation, industrial process heat, and data-center power. Founded by Assil Halimi and Drew Walker and based in Cambridge, Massachusetts, the company modifies the steam generator of proven pressurized water reactor technology to shrink the plant by roughly an order of magnitude without sacrificing power output, turning a decade-long construction project into a factory-built machine that can ship on a truck. Apollo has announced a research collaboration with MIT's Department of Nuclear Science and Engineering to validate its reactor design and has submitted a regulatory engagement plan to the U.S. Nuclear Regulatory Commission, targeting a construction permit application in 2028. This is a hardware/energy company with no public developer or API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apollo-atomics-inc.png
layout: provider
modified: '2026-07-17'
name: Apollo Atomics
nav: Providers
network: true
overview: 'Apollo Atomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Nuclear, Reactors, and Clean Energy.


  Apollo Atomics'' developer surface includes support and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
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
screenshot: https://apis.io/screenshots/apollo-atomics-inc/apollo-atomics-inc-2026-07-25T200704.png
security:
- kind: domain-security
  name: Apollo Atomics Domain Security
  slug: apollo-atomics-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apollo-atomics-inc
tags:
- Company
- Energy
- Nuclear
- Reactors
- Clean Energy
- Deep Tech
- Hardware
- Climate
website: https://www.apolloatomics.com/
---
