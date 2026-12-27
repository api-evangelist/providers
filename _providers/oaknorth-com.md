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
  url: https://oaknorth.com/us/legal/responsible-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/oaknorth-com/llms/oaknorth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oaknorth-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/oaknorth-com/well-known/oaknorth-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oaknorth-com-security.txt
- group: agent
  href: https://artifacts.apis.io/oaknorth-com/well-known/oaknorth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oaknorth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oaknorth-com/hosts/oaknorth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oaknorth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oaknorth-com/vendors/oaknorth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oaknorth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oaknorth.com/us/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oaknorth.com/us/legal/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://oaknorth.com/us/press
- group: company
  title: ''
  type: Blog
  url: https://oaknorth.com/us/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.oaknorth.com/
- group: auth
  href: https://artifacts.apis.io/oaknorth-com/security/oaknorth-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oaknorth-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oaknorth-com/security/oaknorth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oaknorth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oaknorth.com
coverage:
  checked: '2026-12-14'
  detail: Documentation is served as markdown pages on help.oaknorth.com without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://help.oaknorth.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: OakNorth provides entrepreneurial lending solutions for mid‑market companies in the United States and the United Kingdom. Their platform combines data‑driven credit analysis with a digital loan experience, helping businesses access growth capital quickly and transparently. OakNorth’s mission is to support growth on both sides of the Atlantic, offering flexible financing and a partnership approach to help companies scale.
image: https://assets.oaknorth.com/marketing/uploads/8b66ec85-791b-4604-95af-509640eed9e8/OpenGraphGeneric.png
layout: provider
modified: '2026-12-14'
name: OakNorth
nav: Providers
network: true
overview: 'OakNorth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Lending, Fintech, Mid-Market, and United States.


  OakNorth''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 20.4
      score: 18.4
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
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
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - north-america
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OakNorth Domain Security
  slug: oaknorth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OakNorth Vulnerability Disclosure
  slug: oaknorth-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: oaknorth-com
tags:
- Banking
- Lending
- Fintech
- Mid-Market
- United States
- United Kingdom
website: https://oaknorth.com
---
