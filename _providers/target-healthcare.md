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
  href: https://artifacts.apis.io/target-healthcare/hosts/target-healthcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/target-healthcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/target-healthcare/vendors/target-healthcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/target-healthcare-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.target-healthcare.co.uk/support/home?logged_out=true
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://target-healthcare.co.uk/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://target-healthcare.co.uk/assets/docs/Tax-Strategy_November-2024.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Target-Healthcare
- group: auth
  href: https://artifacts.apis.io/target-healthcare/security/target-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/target-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://target-healthcare.co.uk
coverage:
  checked: '2026-12-18'
  detail: The provider's website offers no developer portal or API documentation, only corporate and legal pages.
  evidence:
  - status: 200
    url: https://target-healthcare.co.uk
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Target Healthcare Limited is a UK‑based pharmaceutical manufacturer and wholesaler offering generic, branded and unlicensed medicines. They serve pharmacies, hospitals, dispensing doctors and buying groups across the UK and internationally, promising fast next‑day delivery for orders placed before 17:00. Their mission is to ensure patients receive required medicines quickly and at competitive prices, backed by MHRA approval and dedicated customer service.
image: https://target-healthcare.co.uk/assets/img/og-default.jpg
layout: provider
modified: '2026-12-17'
name: Target Healthcare
nav: Providers
network: true
overview: 'Target Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacy, Wholesale, Healthcare, and United Kingdom.


  Target Healthcare''s developer surface includes support, documentation, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Target Healthcare Domain Security
  slug: target-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: target-healthcare
tags:
- Company
- Pharmacy
- Wholesale
- Healthcare
- United Kingdom
- Pharmaceuticals
website: https://target-healthcare.co.uk
---
