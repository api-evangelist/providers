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
  href: https://artifacts.apis.io/yeshearing/hosts/yeshearing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yeshearing-hosts.yml
- group: other
  href: https://artifacts.apis.io/yeshearing/vendors/yeshearing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yeshearing-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.yeshearing.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yeshearing
- group: auth
  href: https://artifacts.apis.io/yeshearing/security/yeshearing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yeshearing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yeshearing.com
coverage:
  checked: '2026-12-25'
  detail: Portal pages render via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://portal.yeshearing.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-25'
description: Yes Hearing provides affordable, premium hearing aids and comprehensive at‑home audiological care across the United States. Customers can complete a quick online questionnaire, receive personalized hearing‑aid recommendations from licensed specialists, and benefit from flexible financing, a 45‑day risk‑free trial, and ongoing support. The company emphasizes telehealth, virtual fittings, and a network of over 400 hearing professionals delivering modern technology such as AI‑driven devices, Bluetooth streaming, and rechargeable batteries.
layout: provider
modified: '2026-12-25'
name: Yeshearing
nav: Providers
network: true
overview: Yeshearing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hearing, Healthcare, Telehealth, Hearing Aids, and United States.
random_paper: 31
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yeshearing Domain Security
  slug: yeshearing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yeshearing
tags:
- Hearing
- Healthcare
- Telehealth
- Hearing Aids
- United States
website: https://yeshearing.com
---
