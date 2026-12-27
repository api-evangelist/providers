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
- group: other
  href: https://artifacts.apis.io/finantier/hosts/finantier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finantier-hosts.yml
- group: other
  href: https://artifacts.apis.io/finantier/vendors/finantier-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finantier-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finantier
- group: auth
  href: https://artifacts.apis.io/finantier/security/finantier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finantier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finantier.co/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://finantier.co/
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: Finantier is an Open Finance platform operating in Southeast Asia, enabling financial inclusion through account aggregation, e‑KYC, alternative credit scoring, and payment initiation. Backed by Y Combinator W21, it provides technical infrastructure for consumers and MSMEs to securely share financial data with fintech services, driving innovative credit and payment solutions across the region.
image: https://bosblank.com/image/rajamaxwin.webp
layout: provider
modified: '2026-10-20'
name: Finantier
nav: Providers
network: true
overview: Finantier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Open Finance, Southeast Asia, and Fintech.
random_paper: 0
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.38
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finantier/finantier-2026-11-03T132015.png
security:
- kind: domain-security
  name: Finantier Domain Security
  slug: finantier-domain-security
  summary_line: TLSv1.3
slug: finantier
tags:
- Company
- Finance
- Open Finance
- Southeast Asia
- Fintech
website: https://finantier.co/
---
