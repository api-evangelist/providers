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
  type: Security
  url: https://www.sma.de/en/cybersecurity/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/zeversolar/well-known/zeversolar-zeversolar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zeversolar-zeversolar-security.txt
- group: auth
  href: https://artifacts.apis.io/zeversolar/well-known/zeversolar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zeversolar-security.txt
- group: agent
  href: https://artifacts.apis.io/zeversolar/well-known/zeversolar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeversolar-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeversolar/hosts/zeversolar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeversolar-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zeversolar/security/zeversolar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zeversolar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zeversolar/security/zeversolar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeversolar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeversolar.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeversolar.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://www.zeversolar.com/imprint
- group: operate
  title: ''
  type: Contact
  url: https://www.zeversolar.com/contact
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://zeversolar.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Zevercloud (Zeversolar) is a solar energy solutions provider based in Germany, operating under the legal entity 爱士惟新能源技术（江苏）有限公司. The company ceased operations on December 31, 2019, as noted on its website. It offered online claim services and provided contact, privacy, and imprint information. The site lists its ICP registration number and a Chinese governmental link, indicating its registration in China.
layout: provider
modified: '2026-11-16'
name: Zevercloud (Zeversolar)
nav: Providers
network: true
overview: Zevercloud (Zeversolar) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Energy, Germany, and Ceased-Operations.
random_paper: 21
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 13.2
      score: 14.8
      weight: 0.15
    base: 8.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zevercloud (Zeversolar) Domain Security
  slug: zeversolar-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Zevercloud (Zeversolar) Vulnerability Disclosure
  slug: zeversolar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zeversolar
tags:
- Company
- Solar
- Energy
- Germany
- Ceased-Operations
website: https://zeversolar.com/
---
