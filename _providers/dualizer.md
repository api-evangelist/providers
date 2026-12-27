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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/dualizer/hosts/dualizer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dualizer-hosts.yml
- group: other
  href: https://artifacts.apis.io/dualizer/vendors/dualizer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dualizer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dualizer/security/dualizer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dualizer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dualizer.com/
- group: operate
  title: ''
  type: Contact
  url: https://dualizer.com/contact
- group: operate
  title: ''
  type: Support
  url: https://dualizer.com/contact/team
created: '2026-12-15'
description: Dualizer is a Berkeley, California startup backed by Y Combinator (F26) that builds agentic physics simulation for industrial process optimization. Its software turns a process flow diagram, P&ID or legacy flowsheet into a working model, calibrates it with plant data into a secure digital twin, and lets engineers explore design and operating changes through Vantage, a conversational copilot, while a deterministic, physics-based process simulator computes every number for the engineer to audit and approve. The company does not publish a public API or developer documentation on its site.
image: https://dualizer.com/media/dualizer-film-poster.jpg
layout: provider
modified: '2026-12-15'
name: Dualizer
nav: Providers
network: true
overview: 'Dualizer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Process Simulation, Digital Twin, Chemical Engineering, and Industrial Optimization.


  Dualizer''s developer surface includes support and 5 more developer resources.'
plans:
- name: Dualizer Plans Pricing
  plan_count: 0
  slug: dualizer-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Dualizer Rate Limits
  slug: dualizer-rate-limits
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dualizer Domain Security
  slug: dualizer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dualizer
tags:
- Company
- Process Simulation
- Digital Twin
- Chemical Engineering
- Industrial Optimization
- Artificial Intelligence
- AI Agents
website: https://dualizer.com/
---
