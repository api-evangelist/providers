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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: KAST provides a stablecoin account and card platform with API documentation at the guides page.
  name: KAST API
  slug: kast-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kast/llms/kast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kast-llms.txt
- group: agent
  href: https://artifacts.apis.io/kast/well-known/kast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kast-well-known.yml
- group: other
  href: https://artifacts.apis.io/kast/hosts/kast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kast-hosts.yml
- group: other
  href: https://artifacts.apis.io/kast/vendors/kast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kast-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kast.xyz/en/legal/terms-and-conditions-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.kast.xyz/en/blog/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kast.xyz/en/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.kast.xyz/en/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.kast.xyz/en/about/team
- group: docs
  title: ''
  type: Documentation
  url: https://www.kast.xyz/en/blog/guides
- group: company
  title: ''
  type: Blog
  url: https://www.kast.xyz/en/blog
- group: auth
  href: https://artifacts.apis.io/kast/security/kast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kast.xyz/
coverage:
  checked: '2026-12-18'
  detail: Provider's documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.kast.xyz/en/blog/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: KAST provides a stablecoin account and card platform operating in over 170 countries, offering users a US account number, EU IBAN, and a payment card accepted by millions of merchants. The service enables holding digital dollars, receiving payments globally, and spending seamlessly, positioning KAST as a modern digital banking solution for individuals and businesses seeking borderless financial services.
image: https://www.kast.xyz/assets/og/og-image-default.webp
layout: provider
modified: '2026-12-17'
name: KAST
nav: Providers
network: true
overview: 'KAST is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Stablecoins, Digital Banking, Payments, and International.


  KAST''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KAST Domain Security
  slug: kast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kast
tags:
- Fintech
- Stablecoins
- Digital Banking
- Payments
- International
website: https://www.kast.xyz/
---
