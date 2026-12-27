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
  href: https://artifacts.apis.io/genoplan/llms/genoplan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genoplan-llms.txt
- group: other
  href: https://artifacts.apis.io/genoplan/hosts/genoplan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genoplan-hosts.yml
- group: other
  href: https://artifacts.apis.io/genoplan/vendors/genoplan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genoplan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genoplan/security/genoplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genoplan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genoplan.org
coverage:
  checked: '2026-12-02'
  detail: The provider's website provides no developer documentation or public API specifications.
  evidence:
  - status: 200
    url: https://www.genoplan.org
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Genoplan Medical Foundation is a Korean nonprofit organization that operates a network of specialized long‑term care facilities, including Saint Hill Geriatric Hospital and Now Nuri Cancer Hospital. It provides comprehensive elderly care, dialysis services, and precision‑medicine‑focused treatments, emphasizing warm, compassionate nursing and integrated medical support. The foundation’s mission is to deliver high‑standard care through collaboration with medical experts and advanced healthcare technologies.
image: https://cdn.imweb.me/upload/S202511140bc4e192dae3a/2d4acfa0b11be.png
layout: provider
modified: '2026-12-02'
name: Genoplan
nav: Providers
network: true
overview: Genoplan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Non-Profit, Elderly Care, South Korea, and Medical Foundation.
random_paper: 12
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.73
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genoplan/genoplan-2026-12-08T211716.png
security:
- kind: domain-security
  name: Genoplan Domain Security
  slug: genoplan-domain-security
  summary_line: TLSv1.3
slug: genoplan
tags:
- Healthcare
- Non-Profit
- Elderly Care
- South Korea
- Medical Foundation
website: https://www.genoplan.org
---
