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
  href: https://artifacts.apis.io/mimivax/hosts/mimivax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimivax-hosts.yml
- group: other
  href: https://artifacts.apis.io/mimivax/vendors/mimivax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mimivax-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.mimivax.com/Leadership
- group: auth
  href: https://artifacts.apis.io/mimivax/security/mimivax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimivax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mimivax.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mimivax.com/science
- group: docs
  title: ''
  type: APIReference
  url: https://www.mimivax.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mimivax.com/about
coverage:
  checked: '2026-12-16'
  detail: The provider's API reference page returns HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://www.mimivax.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: MimiVax is a clinical-stage immunotherapy company focused on developing SurVaxM, a survivin-targeting vaccine for glioblastoma and other cancers. Founded by neuro‑oncology clinicians, the privately held firm is headquartered in Buffalo, NY, and holds FDA Orphan Drug and Fast Track designations. The company’s mission is to disrupt cancer with innovative immunotherapies, advancing programs through a transparent pipeline and leveraging a founder‑led scientific team.
image: https://www.mimivax.com/og-image.png
layout: provider
modified: '2026-12-16'
name: MimiVax
nav: Providers
network: true
overview: 'MimiVax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Immunotherapy, Oncology, Clinical Stage, Vaccines, and Glioblastoma.


  MimiVax''s developer surface includes documentation, API reference, getting-started guide, and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 10.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MimiVax Domain Security
  slug: mimivax-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mimivax
tags:
- Immunotherapy
- Oncology
- Clinical Stage
- Vaccines
- Glioblastoma
website: https://www.mimivax.com
---
