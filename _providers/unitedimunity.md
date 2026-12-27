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
  href: https://artifacts.apis.io/unitedimunity/hosts/unitedimunity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unitedimunity-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unitedimmunity.co.jp/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unitedimmunity.co.jp/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://unitedimmunity.co.jp/news/detail/series-b-round-finished
- group: auth
  href: https://artifacts.apis.io/unitedimunity/security/unitedimunity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitedimunity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitedimmunity.co.jp
coverage:
  checked: '2026-12-25'
  detail: United Immunity provides biotech services and has no public developer program or API.
  evidence:
  - status: 200
    url: https://unitedimmunity.co.jp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: United Immunity is a Japanese biotechnology company focused on developing innovative immunotherapy platforms, including myeloid‑targeting therapies and in‑vivo cell therapy solutions. The company’s website provides detailed information about its leadership, technology platforms, pipeline, clinical trials, and news releases, reflecting its commitment to advancing immune‑based treatments for serious diseases.
image: https://unitedimmunity.co.jp/_assets/ef90ef24b04a57c22898e9372a4d2418/Sites/Main/Images/logo.svg
layout: provider
modified: '2026-12-24'
name: United Immunity
nav: Providers
network: true
overview: United Immunity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Immunotherapy, Japan, Healthcare, and Life Sciences.
random_paper: 32
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: United Immunity Domain Security
  slug: unitedimunity-domain-security
  summary_line: TLSv1.3
slug: unitedimunity
tags:
- Biotechnology
- Immunotherapy
- Japan
- Healthcare
- Life Sciences
website: https://unitedimmunity.co.jp
---
