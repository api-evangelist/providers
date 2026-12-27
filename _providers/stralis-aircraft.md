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
  href: https://artifacts.apis.io/stralis-aircraft/hosts/stralis-aircraft-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stralis-aircraft-hosts.yml
- group: other
  href: https://artifacts.apis.io/stralis-aircraft/vendors/stralis-aircraft-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stralis-aircraft-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stralis-aircraft/security/stralis-aircraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stralis-aircraft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stralis.aero/
- group: company
  title: ''
  type: Blog
  url: https://www.stralis.aero/updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stralis-aircraft
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stralis.aero/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stralis.aero/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.stralis.aero/privacy
coverage:
  checked: '2026-12-23'
  detail: Stralis Aircraft announced its closure on its own site on 2026-08-19 (taxi-and-farewell update and press-release PDF) after four years building hydrogen-electric aircraft propulsion; the site never carried docs, an API reference or a developer program, and its GitHub org holds only two Rust forks.
  evidence:
  - status: 200
    url: https://www.stralis.aero/updates/taxi-achieved-and-farewell
  - status: 200
    url: https://www.stralis.aero/pdfs/Stralis-press-release-taxi-and-farewell-2026-08.pdf
  - status: 404
    url: https://www.stralis.aero/llms.txt
  - status: 200
    url: https://github.com/stralis-aircraft
  reason: defunct
  state: none
created: '2026-12-23'
description: Stralis Aircraft (Stralis Aircraft Pty Ltd, Brisbane, Australia) was a Y Combinator-backed developer of Stralis-HE, a high-temperature PEM hydrogen-electric propulsion system for UAVs and regional aircraft, which it flight-tested in a retrofitted Beechcraft Bonanza A36. In August 2026 the company announced its closure after taxiing that aircraft on hydrogen fuel cells at Brisbane International Airport. It published no public API, SDK or developer program.
image: https://www.stralis.aero/images/og/default-og.jpg
layout: provider
modified: '2026-12-23'
name: Stralis Aircraft
nav: Providers
network: true
overview: 'Stralis Aircraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Aerospace, Hydrogen, and Fuel Cells.


  Stralis Aircraft''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stralis Aircraft Domain Security
  slug: stralis-aircraft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stralis-aircraft
tags:
- Company
- Aviation
- Aerospace
- Hydrogen
- Fuel Cells
- Electric Propulsion
- Clean Energy
- Australia
website: https://stralis.aero/
---
