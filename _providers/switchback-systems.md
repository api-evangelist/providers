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
  href: https://artifacts.apis.io/switchback-systems/hosts/switchback-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/switchback-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/switchback-systems/vendors/switchback-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/switchback-systems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/switchback-systems/security/switchback-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchback-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switchbacksys.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://switchbacksys.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/switchback-sys/
created: '2026-12-18'
description: Switchback Systems is a San Francisco Bay Area synthetic biology company developing a deployable, plug-and-play benchtop DNA synthesis platform with onboard oligonucleotide synthesis and gene assembly, aimed at faster turnaround, higher sequence fidelity, lower cost and guaranteed confidentiality for scientists in pharmaceuticals, gene therapy, agriculture, diagnostics and beyond. It was the first portfolio company of the General Inception venture studio. The company publishes no public API, developer portal or documentation on its site.
image: https://switchbacksys.com/wp-content/uploads/2021/07/icon-1.svg
layout: provider
modified: '2026-12-24'
name: Switchback Systems
nav: Providers
network: true
overview: Switchback Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, DNA Synthesis, Genomics, and Biotechnology.
plans:
- name: Switchback Systems Plans Pricing
  plan_count: 0
  slug: switchback-systems-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Switchback Systems Rate Limits
  slug: switchback-systems-rate-limits
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Switchback Systems Domain Security
  slug: switchback-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: switchback-systems
tags:
- Company
- Synthetic Biology
- DNA Synthesis
- Genomics
- Biotechnology
- Life Sciences
website: https://switchbacksys.com
---
