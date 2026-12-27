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
  href: https://artifacts.apis.io/solve-therapeutics/hosts/solve-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solve-therapeutics-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/solve-therapeutics/security/solve-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solve-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://solvetx.com/
coverage:
  checked: '2026-12-22'
  detail: The company site returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 202
    url: http://solvetx.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Solve Therapeutics is a biotechnology company focused on developing novel antibody‑drug conjugates (ADCs) for cancer treatment. Leveraging its proprietary CloakLink™ hydrophilic linker technology, the firm aims to deliver highly selective, potent payloads with improved safety profiles. The company’s pipeline includes ADC candidates targeting solid tumors, and it emphasizes precision engineering, innovative chemistry, and partnerships to advance its programs.
layout: provider
modified: '2026-12-22'
name: Solve Therapeutics
nav: Providers
network: true
overview: Solve Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cancer, ADC, Therapeutics, and Healthcare.
random_paper: 15
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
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
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solve Therapeutics Domain Security
  slug: solve-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: solve-therapeutics
tags:
- Biotechnology
- Cancer
- ADC
- Therapeutics
- Healthcare
website: http://solvetx.com/
---
