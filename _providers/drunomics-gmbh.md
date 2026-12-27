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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/drunomics-gmbh/security/drunomics-gmbh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/drunomics-gmbh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/drunomics-gmbh/well-known/drunomics-gmbh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/drunomics-gmbh-security.txt
- group: agent
  href: https://artifacts.apis.io/drunomics-gmbh/well-known/drunomics-gmbh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drunomics-gmbh-well-known.yml
- group: other
  href: https://artifacts.apis.io/drunomics-gmbh/hosts/drunomics-gmbh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drunomics-gmbh-hosts.yml
- group: build
  href: https://artifacts.apis.io/drunomics-gmbh/packages/drunomics-gmbh-packages.yml
  title: ''
  type: SDKs
  url: packages/drunomics-gmbh-packages.yml
- group: build
  href: https://artifacts.apis.io/drunomics-gmbh/packages/drunomics-gmbh-packages.yml
  title: ''
  type: Packages
  url: packages/drunomics-gmbh-packages.yml
- group: auth
  href: https://artifacts.apis.io/drunomics-gmbh/security/drunomics-gmbh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/drunomics-gmbh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/drunomics-gmbh/security/drunomics-gmbh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drunomics-gmbh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drunomics.com/
- group: company
  title: ''
  type: Blog
  url: https://drunomics.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://drunomics.com/en/news
- group: other
  title: ''
  type: Leadership
  url: https://drunomics.com/team
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drunomics.com/datenschutzerklaerung
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drunomics
- group: operate
  title: ''
  type: Contact
  url: https://drunomics.com/en/contact
coverage:
  checked: '2026-11-24'
  detail: drunomics.com is a Drupal agency marketing site with no API, docs host or llms.txt; contract discovery on drunomics.com and api.drunomics.com found no OpenAPI/GraphQL/MCP, and its 62-repo GitHub org holds Drupal modules, not a contract.
  evidence:
  - status: 200
    url: https://drunomics.com/en
  - status: 404
    url: https://drunomics.com/llms.txt
  - status: 200
    url: https://github.com/drunomics
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: drunomics GmbH is an Austrian Drupal development agency (platinum certified Drupal partner) specializing in headless/decoupled Drupal websites, agile development, consulting and hosting. It maintains open-source Drupal modules and PHP tooling under the drunomics vendor on Packagist and GitHub (including Lupus Decoupled), but publishes no public API, developer program or machine-readable API contract of its own.
image: https://cp.drunomics.com/files/styles/facebook/public/2023-07/drunomics_logo_final.png.webp?itok=bnFRWoMD
layout: provider
modified: '2026-11-24'
name: drunomics
nav: Providers
network: true
overview: 'drunomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drupal, Web Development, Agency, and Headless CMS.


  drunomics'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: drunomics Domain Security
  slug: drunomics-gmbh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: drunomics Vulnerability Disclosure
  slug: drunomics-gmbh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: drunomics-gmbh
tags:
- Company
- Drupal
- Web Development
- Agency
- Headless CMS
- Open Source
website: https://drunomics.com/
---
