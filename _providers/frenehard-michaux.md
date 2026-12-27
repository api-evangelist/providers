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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frenehard-michaux.eu/mentions-legales/
- group: company
  title: ''
  type: Newsroom
  url: https://frenehard-michaux.eu/en/news/
- group: other
  href: https://artifacts.apis.io/frenehard-michaux/hosts/frenehard-michaux-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/frenehard-michaux-hosts.yml
- group: auth
  href: https://artifacts.apis.io/frenehard-michaux/security/frenehard-michaux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frenehard-michaux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frenehard-michaux.eu
coverage:
  checked: '2026-12-22'
  detail: The provider’s website contains only corporate information and no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://frenehard-michaux.eu
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Frenehard & Michaux is a private market participant that facilitates secondary transactions for private company shares. It provides a platform for liquidity solutions, tender offers, and investment opportunities, serving both shareholders and private companies. The service includes data intelligence, settlement technology, and capital solutions, aiming to streamline private market transactions and enhance access to private equity investments.
image: https://frenehard-michaux.eu/wp-content/uploads/sites/8/2025/08/Frenehardmichaux-1-1024x393.jpg
layout: provider
modified: '2026-12-02'
name: Frenehard & Michaux
nav: Providers
network: true
overview: Frenehard & Michaux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Private-Market, Liquidity, Secondary-Transactions, Investment, and Data Intelligence.
random_paper: 19
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frenehard-michaux/frenehard-michaux-2026-12-08T210831.png
security:
- kind: domain-security
  name: Frenehard & Michaux Domain Security
  slug: frenehard-michaux-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frenehard-michaux
tags:
- Private-Market
- Liquidity
- Secondary-Transactions
- Investment
- Data Intelligence
website: https://frenehard-michaux.eu
---
