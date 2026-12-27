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
  href: https://artifacts.apis.io/fortuneo/well-known/fortuneo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortuneo-security.txt
- group: agent
  href: https://artifacts.apis.io/fortuneo/well-known/fortuneo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortuneo-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortuneo/hosts/fortuneo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortuneo-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortuneo/vendors/fortuneo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortuneo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fortuneo.fr/mentions-legales-avertissement-legal
- group: company
  title: ''
  type: Blog
  url: https://www.fortuneo.fr/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortuneo
- group: auth
  href: https://artifacts.apis.io/fortuneo/security/fortuneo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortuneo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortuneo.fr
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.fortuneo.fr/api/mcp
  - status: 200
    url: https://www.fortuneo.fr
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Fortuneo is a French online bank offering a range of financial products including banking accounts, savings, investments, insurance, and loans. It provides a digital banking platform with no physical branches, focusing on low fees and competitive interest rates. The company emphasizes sustainability, offering green investment options and transparent pricing for its services.
image: https://images.ctfassets.net/fyyao66zbb07/5FsWTYw1g4gcYCOEp7ccQH/8174ae6ca3665c7a06c69487cb5b4541/Mosaique-hero-mobile.png
layout: provider
modified: '2026-12-01'
name: Fortuneo
nav: Providers
network: true
overview: 'Fortuneo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Finance, Online Banking, and France.


  Fortuneo''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 20.4
      score: 10.2
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortuneo/fortuneo-2026-12-08T210533.png
security:
- kind: domain-security
  name: Fortuneo Domain Security
  slug: fortuneo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fortuneo
tags:
- Company
- Banking
- Finance
- Online Banking
- France
website: https://www.fortuneo.fr
---
