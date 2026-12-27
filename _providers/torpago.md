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
  href: https://artifacts.apis.io/torpago/hosts/torpago-hosts.yml
  title: ''
  type: Hosts
  url: hosts/torpago-hosts.yml
- group: other
  href: https://artifacts.apis.io/torpago/vendors/torpago-vendors.yml
  title: ''
  type: Vendors
  url: vendors/torpago-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.torpago.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.torpago.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.torpago.com/blog
- group: auth
  href: https://artifacts.apis.io/torpago/security/torpago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torpago-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torpago.com
coverage:
  checked: '2026-12-18'
  detail: All attempts to fetch OpenAPI specs from api.torpago.com returned 403/503, and no documentation host is known.
  evidence:
  - status: 403
    url: https://api.torpago.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Torpago provides AI‑powered card infrastructure for banks, enabling them to launch branded business credit cards with real‑time controls, tokenization, and spend‑management tools. Their platform includes a bank admin console driven by AI agents, compliance features, and flexible issuance models for direct issuers or agent programs. Torpago’s solutions help financial institutions automate workflows, control spend, and accelerate time‑to‑market for card programs.
image: https://www.torpago.com/wp-content/uploads/Torpago_OpenGraphImage.jpg
layout: provider
modified: '2026-12-17'
name: Torpago
nav: Providers
network: true
overview: 'Torpago is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Spend Management, Banking Software, Artificial Intelligence, Compliance, and Card Program Management.


  Torpago''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.51
      facet: regulatory
      mean: 20.4
      score: 3.7
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Torpago Domain Security
  slug: torpago-domain-security
  summary_line: TLSv1.3 · DMARC
slug: torpago
tags:
- Spend Management
- Banking Software
- Artificial Intelligence
- Compliance
- Card Program Management
website: https://torpago.com
---
