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
  href: https://artifacts.apis.io/fastjvm/hosts/fastjvm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastjvm-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastjvm/vendors/fastjvm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastjvm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fastjvm/security/fastjvm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastjvm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastjvm.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manycore-com
- group: company
  title: ''
  type: Blog
  url: https://manycore.substack.com/
created: '2026-12-16'
description: FastJVM, whose earlier work appears under the Manycore name on GitHub and Substack, is a Y Combinator-backed company building a high-performance, general-purpose Java Virtual Machine. Its site describes itself as a research index of notes, experiments, patents and disclosures on JVM autoparallelization, bytecode optimization, dynamic dispatch, GraalVM reflection and JVM-to-binary compilation, and states that research is in progress with no product release yet. No public API, developer portal or documentation is published.
image: https://fastjvm.com/fastjvm_flash_08_holo_512.png
layout: provider
modified: '2026-12-16'
name: FastJVM
nav: Providers
network: true
overview: 'FastJVM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Java, JVM, Compilers, and Performance.


  FastJVM''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: FastJVM Plans Pricing
  plan_count: 0
  slug: fastjvm-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: FastJVM Rate Limits
  slug: fastjvm-rate-limits
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FastJVM Domain Security
  slug: fastjvm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fastjvm
tags:
- Company
- Java
- JVM
- Compilers
- Performance
- Developer Tools
website: https://fastjvm.com
---
