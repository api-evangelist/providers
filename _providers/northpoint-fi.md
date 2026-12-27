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
api_count: 1
apis:
- description: NorthPoint provides marketing and compliance tools but does not expose a public API.
  name: NorthPoint API
  slug: northpoint-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/northpoint-fi/llms/northpoint-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northpoint-fi-llms.txt
- group: other
  href: https://artifacts.apis.io/northpoint-fi/hosts/northpoint-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/northpoint-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/northpoint-fi/vendors/northpoint-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/northpoint-fi-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://northpoint.fi/regulations/mica/register-lookup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jukkablomberg
- group: auth
  href: https://artifacts.apis.io/northpoint-fi/security/northpoint-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northpoint-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northpoint.fi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://northpoint.fi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://northpoint.fi/terms
coverage:
  checked: '2026-11-19'
  detail: NorthPoint offers marketing and compliance services without a public API.
  evidence:
  - status: 200
    url: https://northpoint.fi/
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: NorthPoint Marketing Solutions Oy provides fractional CMO, growth marketing, and compliance services tailored for crypto and fintech companies. Based in Helsinki, they combine senior marketing expertise with AI-driven tools to deliver compliance checks, regulatory monitoring, and strategic growth solutions. Their team, led by former CMO of major crypto exchanges, offers hands‑on operator support without middle‑management layers, serving clients across the EU, Asia, and MENA.
image: https://northpoint.fi/img/og-card-2026-10.png
layout: provider
modified: '2026-11-19'
name: NorthPoint Marketing Solutions Oy
nav: Providers
network: true
overview: 'NorthPoint Marketing Solutions Oy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Cryptocurrency, Fintech, Compliance, and Helsinki.


  NorthPoint Marketing Solutions Oy''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NorthPoint Marketing Solutions Oy Domain Security
  slug: northpoint-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northpoint-fi
tags:
- Marketing
- Cryptocurrency
- Fintech
- Compliance
- Helsinki
- Company
website: https://northpoint.fi/
---
