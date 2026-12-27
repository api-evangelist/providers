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
  href: https://artifacts.apis.io/nax/vendors/nax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nax-vendors.yml
- group: other
  href: https://artifacts.apis.io/nax/hosts/nax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nax-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naxgrp.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naxgrp.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: company
  title: ''
  type: Website
  url: https://naxgrp.com/
- group: auth
  href: https://artifacts.apis.io/nax/security/nax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nax-domain-security.yml
coverage:
  checked: '2026-12-16'
  detail: No public API documentation or machine-readable contract was found; attempts to fetch OpenAPI files from the API host returned no response.
  evidence:
  - status: 0
    url: https://api.naxgrp.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-16'
description: NAX is a fintech company founded in 2019 that focuses on blockchain-based digital products. Based in Manhattan Beach, California, NAX aims to commercialize proprietary technology for private market investors. The company is listed on Forge Global, which provides data and trading services for private company shares. NAX operates within the blockchain subsector of fintech, offering solutions that leverage distributed ledger technology to enable secure, transparent financial transactions and asset management.
layout: provider
modified: '2026-12-16'
name: NAX
nav: Providers
network: true
overview: NAX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Blockchain, Private-Market, Digital Assets, and Investment.
random_paper: 7
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NAX Domain Security
  slug: nax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nax
tags:
- Fintech
- Blockchain
- Private-Market
- Digital Assets
- Investment
- Company
website: https://naxgrp.com/
---
