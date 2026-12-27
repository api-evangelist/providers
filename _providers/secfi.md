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
- group: other
  href: https://artifacts.apis.io/secfi/hosts/secfi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/secfi-hosts.yml
- group: other
  href: https://artifacts.apis.io/secfi/vendors/secfi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/secfi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secfi.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://secfi.com/help/account
- group: auth
  title: ''
  type: Security
  url: https://secfi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secfi.com/help/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://secfi.com/news
- group: auth
  href: https://artifacts.apis.io/secfi/security/secfi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secfi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secfi/security/secfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.secfi.com
coverage:
  checked: '2026-12-24'
  detail: No public API documentation or machine‑readable spec was found on secfi.com or its subdomains.
  evidence:
  - status: 404
    url: https://api.secfi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Secfi is a leading financial advisor for tech employees and shareholders, offering liquidity solutions, wealth management, and asset management services. It helps startup employees exercise, sell, or finance their equity, and provides tools, education, and customized strategies to maximize financial outcomes.
image: https://cdn.sanity.io/images/4792q8os/production/3d5470e57692ed10d28583f6d54515f54d1105c1-1200x600.jpg?rect=29,0,1143,600&w=1200&h=630
layout: provider
modified: '2026-12-21'
name: Secfi
nav: Providers
network: true
overview: 'Secfi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Equity, Liquidity, Wealth Management, and Technology.


  Secfi''s developer surface includes support and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 10.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Secfi Domain Security
  slug: secfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Secfi Vulnerability Disclosure
  slug: secfi-vulnerability-disclosure
  summary_line: no policy recorded
slug: secfi
tags:
- Finance
- Equity
- Liquidity
- Wealth Management
- Technology
website: https://www.secfi.com
---
