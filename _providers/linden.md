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
  href: https://artifacts.apis.io/linden/hosts/linden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linden-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linden.com/terms-of-use-and-regulatory-information/
- group: other
  title: ''
  type: Leadership
  url: https://www.linden.com/team/
- group: auth
  href: https://artifacts.apis.io/linden/security/linden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linden.com
coverage:
  checked: '2026-12-14'
  detail: Linden does not publish a public API or developer program; only internal private equity services.
  evidence:
  - status: 0
    url: https://api.linden.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Linden Capital Partners is a private equity firm focused on healthcare investments. Founded to provide capital and strategic support, Linden partners with companies across the healthcare ecosystem, including services, technology, and life sciences. The firm emphasizes long‑term value creation, leveraging deep industry expertise and a collaborative approach to help portfolio companies grow and innovate. Through its network of operating partners and advisors, Linden aims to drive operational improvements and support transformative initiatives in the healthcare sector.
image: https://www.linden.com/logo.png
layout: provider
modified: '2026-12-14'
name: Linden
nav: Providers
network: true
overview: Linden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Healthcare, Investment, and Portfolio.
random_paper: 34
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Linden Domain Security
  slug: linden-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linden
tags:
- Company
- Private Equity
- Healthcare
- Investment
- Portfolio
website: https://linden.com
---
