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
- description: API for Bonum Tx platform providing access to therapeutic data and program information.
  name: Bonum Tx API
  slug: bonum-tx-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bonumtherapeutics/hosts/bonumtherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bonumtherapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/bonumtherapeutics/vendors/bonumtherapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bonumtherapeutics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bonumtx.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://bonumtx.com/news/
- group: auth
  href: https://artifacts.apis.io/bonumtherapeutics/security/bonumtherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonumtherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bonumtx.com
- group: other
  href: https://artifacts.apis.io/bonumtherapeutics/privacy/bonumtherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonumtherapeutics-privacy-policy.yml
coverage:
  checked: '2026-10-02'
  detail: Main site loads content via JavaScript, preventing static spec discovery.
  evidence:
  - status: 200
    url: https://bonumtx.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-02'
description: Bonumtherapeutics, operating as Bonum Tx, develops antibody‑controlled therapeutics that deliver potent activity only where needed, aiming to improve safety and efficacy across oncology, autoimmunity, metabolic disorders, and pain management. The company leverages a novel regulated protein platform validated by Roche’s acquisition of its predecessor Good Therapeutics in 2022, and is advancing preclinical programs targeting immune cells and tumor microenvironments.
layout: provider
modified: '2026-10-02'
name: Bonumtherapeutics
nav: Providers
network: true
overview: Bonumtherapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Antibody, and Oncology.
random_paper: 2
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bonumtherapeutics/bonumtherapeutics-2026-11-03T122217.png
security:
- kind: domain-security
  name: Bonumtherapeutics Domain Security
  slug: bonumtherapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: bonumtherapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Antibody
- Oncology
website: https://bonumtx.com
---
