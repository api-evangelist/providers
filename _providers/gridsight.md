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
  href: https://artifacts.apis.io/gridsight/hosts/gridsight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridsight-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridsight/vendors/gridsight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridsight-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gridsight/security/gridsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gridsight.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gridsight.ai/newsroom
- group: other
  title: ''
  type: CaseStudies
  url: https://www.gridsight.ai/customers
- group: company
  title: ''
  type: Careers
  url: https://www.gridsight.ai/careers
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gridsight.ai/
- group: operate
  title: ''
  type: Contact
  url: https://calendly.com/gridsight/demo
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/gridsight
- group: other
  title: ''
  type: X
  url: https://x.com/gridsight
created: '2026-12-16'
description: Gridsight builds an AI-driven electrical digital twin and unified capacity management platform for electricity distribution utilities. It combines physics-based powerflow modelling, AMI, GIS, SCADA and DER data with AI agents to show utilities what their networks can carry, where and when, supporting hosting capacity analysis, flexible interconnection and energization screening, dynamic curtailment quantification, grid visibility and DER orchestration. Customers include Endeavour Energy in Australia; the company is backed by Insight Partners. No public developer API, documentation or developer portal is published on its website.
image: https://cdn.prod.website-files.com/697b235234a22a0ab949c41a/69805a7600401fa19e0bf287_gridsight-OpenGraph.png
layout: provider
modified: '2026-12-16'
name: Gridsight
nav: Providers
network: true
overview: Gridsight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Utilities, Digital Twin, and Artificial Intelligence.
plans:
- name: Gridsight Plans Pricing
  plan_count: 0
  slug: gridsight-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Gridsight Rate Limits
  slug: gridsight-rate-limits
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 13.2
      score: 7.0
      weight: 0.15
    base: 6.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 6.4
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
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gridsight Domain Security
  slug: gridsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridsight
tags:
- Company
- Energy
- Electric Utilities
- Digital Twin
- Artificial Intelligence
- Distributed Energy Resources
- Grid Management
website: https://www.gridsight.ai/
---
