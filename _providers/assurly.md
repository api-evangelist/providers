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
  href: https://artifacts.apis.io/assurly/vendors/assurly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assurly-vendors.yml
- group: agent
  href: https://artifacts.apis.io/assurly/llms/assurly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assurly-llms.txt
- group: auth
  href: https://artifacts.apis.io/assurly/well-known/assurly-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assurly-help-security.txt
- group: agent
  href: https://artifacts.apis.io/assurly/well-known/assurly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assurly-well-known.yml
- group: other
  href: https://artifacts.apis.io/assurly/hosts/assurly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assurly-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.assurly.com/fr/
- group: company
  title: ''
  type: Blog
  url: https://www.assurly.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.assurly.com/
- group: auth
  href: https://artifacts.apis.io/assurly/security/assurly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assurly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.assurly.com
coverage:
  checked: 2026-09-26
  detail: Help site provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://help.assurly.com/fr/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Assurly provides online loan insurance services, allowing borrowers to obtain mortgage, student, and personal loan protection entirely digitally. Their platform offers quick quotes, customizable coverage, and seamless integration with lenders, aiming to simplify the borrowing process and reduce risk for both borrowers and financial institutions. Assurly operates across France and Europe, emphasizing transparency, speed, and customer support throughout the insurance journey.
layout: provider
modified: '2026-09-26'
name: Assurly
nav: Providers
network: true
overview: 'Assurly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Fintech, Loans, Digital, and Europe.


  Assurly''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 16.6
      score: 8.0
      weight: 0.15
    base: 10.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assurly/assurly-2026-10-11T100606.png
security:
- kind: domain-security
  name: Assurly Domain Security
  slug: assurly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: assurly
tags:
- Insurance
- Fintech
- Loans
- Digital
- Europe
website: https://www.assurly.com
---
