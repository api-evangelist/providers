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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GrabGPU Agentic Access
  operation_count: 1
  slug: grabgpu-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://grabgpu.com
  baseurl_source: declared
  description: The Search API from GrabGPU — 1 operation(s) for search.
  name: GrabGPU Search API
  slug: grabgpu-com-search-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/grabgpu-com/agentic-access/grabgpu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grabgpu-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/grabgpu-com/rules/grabgpu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/grabgpu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/grabgpu-com/conformance/grabgpu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grabgpu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grabgpu-com/llms/grabgpu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grabgpu-com-llms.txt
- group: other
  href: https://artifacts.apis.io/grabgpu-com/hosts/grabgpu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grabgpu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/grabgpu-com/vendors/grabgpu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grabgpu-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grabgpu.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://grabgpu.com/blog/
- group: auth
  href: https://artifacts.apis.io/grabgpu-com/security/grabgpu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grabgpu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grabgpu.com/
created: '2026-11-10'
description: GrabGPU provides an independent index of cloud GPU rental prices and live availability, aggregating data from public provider APIs. It offers a free price API, detailed GPU listings, and comparison tools for users to find the best cloud GPU options across major providers.
image: https://grabgpu.com/og.png
layout: provider
modified: '2026-11-10'
name: GrabGPU
nav: Providers
network: true
overview: 'GrabGPU publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Cloud GPU.


  The GrabGPU catalog on APIs.io includes 1 Spectral governance ruleset.


  GrabGPU''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: GrabGPU API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: grabgpu-com-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/grabgpu-com/grabgpu-com-2026-12-08T213042.png
security:
- kind: domain-security
  name: GrabGPU Domain Security
  slug: grabgpu-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: grabgpu-com
tags:
- Cloud GPU
website: https://grabgpu.com/
---
