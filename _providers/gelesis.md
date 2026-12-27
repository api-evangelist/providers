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
api_count: 1
apis:
- description: Public API not found; documentation pages do not expose machine‑readable specifications.
  name: Gelesis API
  slug: gelesis-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gelesis/hosts/gelesis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gelesis-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/gelesis/security/gelesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gelesis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gelesis.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gelesis.com/en/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.gelesis.com/en/cookie-policy/
coverage:
  checked: '2026-12-02'
  detail: Gelesis provides no public developer program or API documentation with machine‑readable specifications.
  evidence:
  - status: 200
    url: https://www.gelesis.com/en/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Gelesis develops hydrogel‑based medical devices for weight management and metabolic health. The company leverages biomimicry to create oral, super‑absorbent hydrogel therapies that act locally in the gastrointestinal tract to influence satiety signals and support long‑term health outcomes. Their flagship product, Plenity, is a prescription‑only, non‑surgical weight‑management solution targeting obesity and related chronic diseases.
layout: provider
modified: '2026-12-02'
name: Gelesis
nav: Providers
network: true
overview: Gelesis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Medical Devices, Weight Management, Hydrogel, and Metabolic Health.
random_paper: 28
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 8.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gelesis/gelesis-2026-12-08T211525.png
security:
- kind: domain-security
  name: Gelesis Domain Security
  slug: gelesis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gelesis
tags:
- Biotechnology
- Medical Devices
- Weight Management
- Hydrogel
- Metabolic Health
website: https://www.gelesis.com/en/
---
