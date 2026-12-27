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
- description: EeroQ provides quantum hardware information but no public machine‑readable API specification is available.
  name: EeroQ API
  slug: eeroq-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/eeroq/hosts/eeroq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eeroq-hosts.yml
- group: other
  href: https://artifacts.apis.io/eeroq/vendors/eeroq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eeroq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eeroq/security/eeroq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eeroq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eeroq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.eeroq.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.eeroq.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.eeroq.com/careers/
coverage:
  checked: '2026-12-01'
  detail: The provider's website contains only HTML documentation and no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.eeroq.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: EeroQ is a quantum hardware company developing scalable qubit control chips using standard CMOS technology and superfluid helium. Their approach enables wafer‑scale manufacturing of electron spin qubits, aiming to build large‑scale quantum computers. The team includes experts in quantum engineering, fabrication, and policy, and the company is featured in major tech and science outlets.
layout: provider
modified: '2026-11-30'
name: EeroQ
nav: Providers
network: true
overview: 'EeroQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum, Hardware, Semiconductors, and Research.


  EeroQ''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: EeroQ Domain Security
  slug: eeroq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eeroq
tags:
- Company
- Quantum
- Hardware
- Semiconductors
- Research
website: https://www.eeroq.com/
---
