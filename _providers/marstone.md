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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/marstone/hosts/marstone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marstone-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marstone.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.marstone.com/press
- group: auth
  href: https://artifacts.apis.io/marstone/security/marstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marstone.com
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine‑readable spec is available on Marstone's website.
  evidence:
  - status: 200
    url: https://www.marstone.com
  reason: no-developer-program
  state: unreadable
created: '2026-12-15'
description: Marstone is a digital wealth management platform that provides white‑label investing solutions for financial institutions, including banks, credit unions, wealth managers and asset managers. The company offers a turnkey Marstone Wealth product and a customizable Marstone Platform, integrating with custodians such as Pershing. It focuses on enhancing financial literacy, inclusion, and customer relationships through technology and advisory services.
image: https://framerusercontent.com/images/JRHEGgufq1iQxs8RucOacMolLg.png
layout: provider
modified: '2026-12-15'
name: Marstone
nav: Providers
network: true
overview: Marstone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, and Digital Investing.
random_paper: 33
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 5.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marstone Domain Security
  slug: marstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marstone
tags:
- Company
- Fintech
- Wealth Management
- Digital Investing
website: https://www.marstone.com
---
