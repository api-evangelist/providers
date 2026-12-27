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
  href: https://artifacts.apis.io/snbioscience/hosts/snbioscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snbioscience-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://snbioscience.com/news/investor.php
- group: auth
  href: https://artifacts.apis.io/snbioscience/security/snbioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snbioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snbioscience.com
coverage:
  checked: '2026-12-22'
  detail: The company website provides no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://snbioscience.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: SN BioScience is a research‑focused biotechnology company based in Seongnam, South Korea. It develops innovative drug delivery technologies and leverages nanomedicine to create novel therapeutics for oncology, immunology, and metabolic diseases. The firm operates a robust pipeline of pre‑clinical and clinical programs and collaborates with global partners to advance its candidates.
image: https://snbioscience.com/common/img/layout/logo_color.png
layout: provider
modified: '2026-12-22'
name: Snbioscience
nav: Providers
network: true
overview: Snbioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Nanomedicine, Drug Delivery, Oncology, and South Korea.
random_paper: 29
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snbioscience Domain Security
  slug: snbioscience-domain-security
  summary_line: TLSv1.2 · DMARC
slug: snbioscience
tags:
- Biotechnology
- Nanomedicine
- Drug Delivery
- Oncology
- South Korea
website: https://snbioscience.com
---
