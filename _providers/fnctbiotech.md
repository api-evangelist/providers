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
- group: agent
  href: https://artifacts.apis.io/fnctbiotech/llms/fnctbiotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fnctbiotech-llms.txt
- group: other
  href: https://artifacts.apis.io/fnctbiotech/hosts/fnctbiotech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fnctbiotech-hosts.yml
- group: other
  href: https://artifacts.apis.io/fnctbiotech/vendors/fnctbiotech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fnctbiotech-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://fnctbiotech.com/media
- group: auth
  href: https://artifacts.apis.io/fnctbiotech/security/fnctbiotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fnctbiotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fnctbiotech.com
coverage:
  checked: '2026-12-02'
  detail: No machine‑readable API specification was found on fnctbiotech.com or its API host.
  evidence:
  - status: 200
    url: https://fnctbiotech.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FNCT Biotech is a biotechnology company focused on developing innovative antibody therapeutics to treat serious diseases such as idiopathic pulmonary fibrosis and cancer. The firm combines cutting‑edge science with advanced biopharmaceutical research to create next‑generation therapies, aiming to improve patient outcomes and advance the field of antibody drug development.
image: https://cdn.imweb.me/upload/S2025031843c979fafeed6/b3ca7ae95869c.png
layout: provider
modified: '2026-12-01'
name: FNCT Biotech
nav: Providers
network: true
overview: FNCT Biotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Antibody Therapeutics, Healthcare, and Research.
random_paper: 1
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fnctbiotech/fnctbiotech-2026-12-08T210304.png
security:
- kind: domain-security
  name: FNCT Biotech Domain Security
  slug: fnctbiotech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fnctbiotech
tags:
- Company
- Biotechnology
- Antibody Therapeutics
- Healthcare
- Research
website: https://fnctbiotech.com
---
