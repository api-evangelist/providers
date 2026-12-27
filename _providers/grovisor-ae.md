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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/grovisor-ae/llms/grovisor-ae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grovisor-ae-llms.txt
- group: agent
  href: https://artifacts.apis.io/grovisor-ae/well-known/grovisor-ae-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grovisor-ae-well-known.yml
- group: other
  href: https://artifacts.apis.io/grovisor-ae/hosts/grovisor-ae-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grovisor-ae-hosts.yml
- group: other
  href: https://artifacts.apis.io/grovisor-ae/vendors/grovisor-ae-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grovisor-ae-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grovisor
- group: auth
  href: https://artifacts.apis.io/grovisor-ae/security/grovisor-ae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grovisor-ae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grovisor.ae/
- group: company
  title: ''
  type: Blog
  url: https://grovisor.ae/blog/
coverage:
  checked: '2026-11-10'
  detail: The site provides no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://grovisor.ae/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Grovisor provides tax, accounting, and business setup services for SMEs in the United Arab Emirates. Their offerings include VAT and corporate tax compliance, bookkeeping, audit coordination, company formation, licensing, ERP implementation, ICV certification, and AML/CFT compliance through their GroAML solution. The firm emphasizes practical advisory, timely filings, and dedicated support to help businesses stay compliant and focus on growth.
image: https://grovisor.ae/assets/images/og-card.png
layout: provider
modified: '2026-11-10'
name: Grovisor
nav: Providers
network: true
overview: 'Grovisor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, Accounting, Business-Setup, and United Arab Emirates.


  Grovisor''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.69
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grovisor-ae/grovisor-ae-2026-12-08T213424.png
security:
- kind: domain-security
  name: Grovisor Domain Security
  slug: grovisor-ae-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grovisor-ae
tags:
- Finance
- Tax
- Accounting
- Business-Setup
- United Arab Emirates
website: https://grovisor.ae/
---
