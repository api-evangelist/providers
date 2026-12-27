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
  href: https://artifacts.apis.io/imec/hosts/imec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imec-hosts.yml
- group: other
  href: https://artifacts.apis.io/imec/vendors/imec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imec-vendors.yml
- group: build
  href: https://artifacts.apis.io/imec/packages/imec-packages.yml
  title: ''
  type: SDKs
  url: packages/imec-packages.yml
- group: build
  href: https://artifacts.apis.io/imec/packages/imec-packages.yml
  title: ''
  type: Packages
  url: packages/imec-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imec-int.com/en/terms-use-elprep
- group: company
  title: ''
  type: Newsroom
  url: https://www.imec-int.com/en/press/polar-collaborates-ic-link-imec-manufacture-8-inch-gan-technology
- group: auth
  href: https://artifacts.apis.io/imec/security/imec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.imec-int.com/en
- group: start
  title: ''
  type: Portal
  url: https://portal.imec-int.com/
- group: operate
  title: ''
  type: Support
  url: https://www.imec-int.com/en/partner-access/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imec-int.com/en/privacy-statement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imec-int
coverage:
  checked: '2026-11-24'
  detail: imec exposes no public API or developer docs; its only machine-facing surface, portal.imec-int.com, is a login-gated portal for industrial research partners with a support form for login issues.
  evidence:
  - status: 200
    url: https://portal.imec-int.com/
  - status: 200
    url: https://www.imec-int.com/en/partner-access/support
  reason: partner-login
  state: gated
created: '2026-11-24'
description: imec is a Belgium-headquartered research and innovation hub in nanoelectronics and digital technologies, working with industry partners on semiconductor process technology, chip design, photonics, life sciences and AI. It runs a partner portal (portal.imec-int.com) behind a login for its industrial partners, and publishes no public developer API, OpenAPI contract or developer documentation.
image: https://www.imec-int.com/sites/default/files/imported/share-image_1.jpg
layout: provider
modified: '2026-11-24'
name: Imec
nav: Providers
network: true
overview: 'Imec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Semiconductors, Nanoelectronics, and Belgium.


  Imec''s developer surface includes developer portal, support, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imec/imec-2026-12-08T220105.png
security:
- kind: domain-security
  name: Imec Domain Security
  slug: imec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imec
tags:
- Company
- Research
- Semiconductors
- Nanoelectronics
- Belgium
- Partner Portal
website: https://www.imec-int.com/en
---
