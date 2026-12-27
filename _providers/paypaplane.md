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
  title: ''
  type: Compliance
  url: https://www.paypaplane.com/security
- group: agent
  href: https://artifacts.apis.io/paypaplane/llms/paypaplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paypaplane-llms.txt
- group: other
  href: https://artifacts.apis.io/paypaplane/hosts/paypaplane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paypaplane-hosts.yml
- group: other
  href: https://artifacts.apis.io/paypaplane/vendors/paypaplane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paypaplane-vendors.yml
- group: build
  href: https://artifacts.apis.io/paypaplane/packages/paypaplane-packages.yml
  title: ''
  type: SDKs
  url: packages/paypaplane-packages.yml
- group: build
  href: https://artifacts.apis.io/paypaplane/packages/paypaplane-packages.yml
  title: ''
  type: Packages
  url: packages/paypaplane-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.paypaplane.com/support/home
- group: auth
  title: ''
  type: Security
  url: https://www.paypaplane.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paypaplane.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paypaplane.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paypaplane
- group: auth
  href: https://artifacts.apis.io/paypaplane/security/paypaplane-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paypaplane-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paypaplane/security/paypaplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paypaplane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paypaplane.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.paypaplane.com/mcp
  - status: 200
    url: https://www.paypaplane.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Paypa Plane is an Australian fintech company that enables smart payment agreements for recurring payments. It offers a platform for businesses to create, manage and automate consent‑driven payment flows, providing transparency, security and strong consent. Founded in 2017, the company serves banks and merchants with tools such as PayTo and a developer portal.
image: https://cdn.prod.website-files.com/670c8f52a4b9a20627e36191/6b0e1e5359581994917d5a82_Option%20A%20Navy%401x.png
layout: provider
modified: '2026-12-18'
name: Paypa Plane
nav: Providers
network: true
overview: 'Paypa Plane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Recurring Payments, Smart Contracts, Security, and Compliance.


  Paypa Plane''s developer surface includes support, pricing, documentation, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 20.4
      score: 11.0
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paypa Plane Domain Security
  slug: paypaplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paypa Plane Trust Center
  slug: paypaplane-trust-center
  summary_line: SOC 2, ISO 27001
slug: paypaplane
tags:
- Payments
- Recurring Payments
- Smart Contracts
- Security
- Compliance
- Banking
website: https://www.paypaplane.com
---
