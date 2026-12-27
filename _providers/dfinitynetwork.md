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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for DFINITY services as discovered at shop.dfinity.org/api/graphql.
  name: DFINITY GraphQL API
  slug: dfinity-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dfinitynetwork/llms/dfinitynetwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dfinitynetwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/dfinitynetwork/well-known/dfinitynetwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dfinitynetwork-well-known.yml
- group: other
  href: https://artifacts.apis.io/dfinitynetwork/hosts/dfinitynetwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dfinitynetwork-hosts.yml
- group: other
  href: https://artifacts.apis.io/dfinitynetwork/vendors/dfinitynetwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dfinitynetwork-vendors.yml
- group: build
  href: https://artifacts.apis.io/dfinitynetwork/packages/dfinitynetwork-packages.yml
  title: ''
  type: SDKs
  url: packages/dfinitynetwork-packages.yml
- group: build
  href: https://artifacts.apis.io/dfinitynetwork/packages/dfinitynetwork-packages.yml
  title: ''
  type: Packages
  url: packages/dfinitynetwork-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dfinity.org/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.dfinity.org
- group: operate
  title: ''
  type: Roadmap
  url: https://dfinity.org/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dfinity.org/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://dfinity.org/media
- group: other
  title: ''
  type: Leadership
  url: https://dfinity.org/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dfinity
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dfinity.org/
- group: auth
  href: https://artifacts.apis.io/dfinitynetwork/security/dfinitynetwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dfinitynetwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dfinity.org
created: '2026-11-30'
description: The DFINITY Foundation is a Swiss‑based not‑for‑profit organization that develops the Internet Computer, a tamper‑proof, decentralized cloud platform. It provides serverless compute with built‑in persistent state, enabling applications to run as stateful containers without reliance on traditional databases. The foundation advances cryptography and distributed systems research, offering open‑source tools, SDKs, and a developer ecosystem for building scalable, censorship‑resistant services.
image: https://dfinity.org/img/share-home.jpg
layout: provider
modified: '2026-11-30'
name: DFINITY Foundation
nav: Providers
network: true
overview: 'DFINITY Foundation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cloud, Open Source, and Not-for-profit.


  DFINITY Foundation''s developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DFINITY Foundation Domain Security
  slug: dfinitynetwork-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dfinitynetwork
tags:
- Company
- Blockchain
- Cloud
- Open Source
- Not-for-profit
website: https://dfinity.org
---
