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
  href: https://artifacts.apis.io/mdalgorithms-inc/hosts/mdalgorithms-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mdalgorithms-inc-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mdalgorithms-inc/security/mdalgorithms-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdalgorithms-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mdalgorithms.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mdalgorithms.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: MDalgorithms Inc. is a dermatologist‑recommended, AI‑powered health‑tech company that democratizes personalized skincare and hair care. Since 2017 it has delivered over‑the‑counter solutions for acne, hair regrowth, and anti‑aging, leveraging proprietary AI to analyze skin and scalp images and create customized treatment kits. Its brands MDacne, MDhair and Nuvane offer AI‑driven products and supplements aimed at improving skin health and longevity for a broad consumer base.
layout: provider
modified: '2026-12-21'
name: MDalgorithms Inc.
nav: Providers
network: true
overview: MDalgorithms Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Skincare, Dermatology, and Health Tech.
random_paper: 10
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 8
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
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MDalgorithms Inc. Domain Security
  slug: mdalgorithms-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mdalgorithms-inc
tags:
- Company
- Artificial Intelligence
- Skincare
- Dermatology
- Health Tech
website: https://www.mdalgorithms.com
---
