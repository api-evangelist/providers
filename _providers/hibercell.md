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
- description: API reference not publicly documented; no machine-readable contract discovered.
  name: HiberCell API
  slug: hibercell-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hibercell/hosts/hibercell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hibercell-hosts.yml
- group: other
  href: https://artifacts.apis.io/hibercell/vendors/hibercell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hibercell-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hibercell.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hibercell.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://hibercell.com/news/aveo-and-hibercell-announce-hc-5404-development-and-option-agreement/
- group: auth
  href: https://artifacts.apis.io/hibercell/security/hibercell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hibercell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hibercell.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite probing known API host and docs pages.
  evidence:
  - status: 0
    url: https://api.hibercell.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HiberCell is a biotechnology company focused on targeting the Integrated Stress Response (ISR) pathway in cancer treatment resistance, relapse, and metastasis. By developing differentiated therapies that modulate ISR, HiberCell aims to improve patient outcomes and extend cancer‑free survival. The company conducts pre‑clinical and early‑phase clinical programs, collaborates with academic and industry partners, and publishes research on stress response mechanisms in oncology.
layout: provider
modified: '2026-12-03'
name: HiberCell
nav: Providers
network: true
overview: HiberCell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Oncology, Cancer, Integrated Stress Response, and Therapeutics.
random_paper: 18
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hibercell/hibercell-2026-12-08T214553.png
security:
- kind: domain-security
  name: HiberCell Domain Security
  slug: hibercell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hibercell
tags:
- Biotechnology
- Oncology
- Cancer
- Integrated Stress Response
- Therapeutics
website: https://hibercell.com/
---
