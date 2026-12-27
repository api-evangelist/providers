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
  href: https://artifacts.apis.io/procmart/hosts/procmart-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/procmart-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.procmart.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.procmart.com/
- group: auth
  href: https://artifacts.apis.io/procmart/security/procmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.procmart.com
coverage:
  checked: '2026-12-20'
  detail: Developer portals return HTML pages without OpenAPI or other machine-readable contracts.
  evidence:
  - status: 200
    url: https://dev.procmart.com/openopenapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: ProcMart is a B2B marketplace that streamlines indirect procurement and supply chain operations across India, Malaysia, and Indonesia. It offers technology‑driven solutions for MRO, packaging, biofuel, and utilities, helping manufacturers and distributors reduce costs and improve efficiency. The company provides a digital platform for sourcing, analytics, and sustainable procurement, and maintains a corporate blog, press releases, and a downloadable brochure.
layout: provider
modified: '2026-12-19'
name: Procmart
nav: Providers
network: true
overview: 'Procmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Marketplace, Procurement, Supply Chain, and India.


  Procmart''s developer surface includes engineering blog, documentation, and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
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
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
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
  name: Procmart Domain Security
  slug: procmart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: procmart
tags:
- B2B
- Marketplace
- Procurement
- Supply Chain
- India
website: https://www.procmart.com
---
