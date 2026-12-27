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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verified.realestate/terms
- group: auth
  href: https://artifacts.apis.io/verified-realestate/security/verified-realestate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/verified-realestate-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/verified-realestate/llms/verified-realestate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verified-realestate-llms.txt
- group: auth
  href: https://artifacts.apis.io/verified-realestate/well-known/verified-realestate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verified-realestate-security.txt
- group: agent
  href: https://artifacts.apis.io/verified-realestate/well-known/verified-realestate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verified-realestate-well-known.yml
- group: other
  href: https://artifacts.apis.io/verified-realestate/hosts/verified-realestate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verified-realestate-hosts.yml
- group: other
  href: https://artifacts.apis.io/verified-realestate/vendors/verified-realestate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verified-realestate-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://community.verified.realestate/news
- group: auth
  href: https://artifacts.apis.io/verified-realestate/security/verified-realestate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verified-realestate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verified-realestate/security/verified-realestate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verified-realestate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verified.realestate/
- group: company
  title: ''
  type: Blog
  url: https://verified.realestate
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verified.realestate/privacy-policy
coverage:
  checked: '2026-11-28'
  detail: No public API specification found at https://api.verified.realestate/openapi.json (no response)
  evidence:
  - status: 0
    url: https://api.verified.realestate/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Verified.RealEstate is a Chennai‑based real‑estate advisory and verification platform serving Tamil Nadu. It offers a suite of services including land verification, title checks, RERA lookups, property valuation, escrow, and construction approvals. The company operates under Gen Z Real Estate Private Limited and provides tools for buyers, sellers, investors, and developers to ensure transparent and compliant transactions.
image: https://verified.realestate/assets/images/assets/og-welcome.jpg
layout: provider
modified: '2026-11-27'
name: Verified.RealEstate
nav: Providers
network: true
overview: 'Verified.RealEstate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Verification, Advisory, Tamil Nadu, and Services.


  Verified.RealEstate''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Verified.RealEstate Domain Security
  slug: verified-realestate-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Verified.RealEstate Vulnerability Disclosure
  slug: verified-realestate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verified-realestate
tags:
- Real Estate
- Property Verification
- Advisory
- Tamil Nadu
- Services
website: https://verified.realestate/
---
