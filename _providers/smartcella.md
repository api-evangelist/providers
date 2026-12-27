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
  href: https://artifacts.apis.io/smartcella/hosts/smartcella-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartcella-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartcella.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartcella.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.smartcella.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.smartcella.com/about/management/
- group: auth
  href: https://artifacts.apis.io/smartcella/security/smartcella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartcella-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartcella.com/
coverage:
  checked: '2026-12-21'
  detail: No public API documentation or machine‑readable contract was found on the provider's domain.
  evidence:
  - status: 404
    url: https://api.smartcella.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SmartCella Holding AB is an international biotech company focused on developing first‑in‑class delivery platforms for targeted therapies. Their mission is to unlock the full potential of targeted therapies for patients in need, leveraging innovative cell‑therapy delivery technologies. Founded in 2015 as ProCella and SmartWise, they have grown through collaborations with major pharma such as AstraZeneca and secured significant investment to advance regenerative medicine solutions.
layout: provider
modified: '2026-12-21'
name: SmartCella
nav: Providers
network: true
overview: SmartCella is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Therapy, Regenerative Medicine, Targeted Delivery, and Sweden.
random_paper: 24
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmartCella Domain Security
  slug: smartcella-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smartcella
tags:
- Biotechnology
- Cell Therapy
- Regenerative Medicine
- Targeted Delivery
- Sweden
website: https://www.smartcella.com/
---
