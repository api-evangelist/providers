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
- group: auth
  href: https://artifacts.apis.io/assurely/security/assurely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assurely-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/assurely/security/assurely-domain-security.yml
  title: Assurely domain security posture (probed)
  type: DomainSecurity
  url: security/assurely-domain-security.yml
- group: design
  href: https://artifacts.apis.io/assurely/lifecycle/assurely-lifecycle.yml
  title: Assurely lifecycle and public-estate status
  type: Lifecycle
  url: lifecycle/assurely-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/assurely/conformance/assurely-conformance.yml
  title: Assurely standards conformance (cross-cutting + US P&C insurance)
  type: Conformance
  url: conformance/assurely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/assurely/llms/assurely-llms.txt
  title: Assurely llms.txt
  type: LLMsTxt
  url: llms/assurely-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.assurely.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assurely
created: '2026-07-25'
description: Assurely is a United States insurtech and managing general agent (MGA) founded by David Carpentier and Ty Sagalow that builds and distributes commercial property-and-casualty insurance for companies with unconventional funding models, most notably TigerMark, a directors-and-officers (D&O) product written for Regulation CF / Regulation A crowdfunding issuers and early-stage startups that incumbent carriers decline. Assurely positioned itself as an "Insurance-as-a-Service" (IaaS) provider embedding industry-specific products plus a multi-carrier marketplace into vertical SaaS operating systems in fintech and capital raising, proptech and construction, property management, blockchain and digital assets, and SMB marketplaces (named partners include Wefunder, Silicon Prairie, Fairmint, Dalmore Group, Buildertrend and CoConstruct), and stated licensing in all 50 states and Bermuda. Its API posture is the honest floor of this sector — no public, self-serve developer portal, no API
  reference, and no downloadable OpenAPI was ever published. "Embedded" here meant a commercial partnership with white-labeled quote-and-bind web flows on client.assurely.com and tigermark.assurely.com plus human advisory and administration, not a documented partner API. Assurely was acquired by Equal Parts on 2025-06-26, and as of the 2026-07-25 review its entire public surface is offline — www.assurely.com returns HTTP 404 as an expired Squarespace site, and api./client./tigermark.assurely.com are dangling CNAMEs to a deleted AWS load balancer. Home market is the United States.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Assurely
nav: Providers
network: true
overview: Assurely is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Insurtech, Embedded Insurance, and Managing General Agent.
random_paper: 8
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 16.6
      score: 5.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assurely/assurely-2026-12-08T193055.png
security:
- kind: domain-security
  name: Assurely Domain Security
  slug: assurely-domain-security
  summary_line: TLSv1.3
slug: assurely
tags:
- Insurance
- United States
- Insurtech
- Embedded Insurance
- Managing General Agent
- Property and Casualty
- Directors and Officers
- Brokerage
- Crowdfunding
website: https://www.assurely.com/
---
