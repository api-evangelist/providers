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
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.spinncloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.spinncloud.com/
- group: agent
  href: https://artifacts.apis.io/spinncloud/llms/spinncloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spinncloud-llms.txt
- group: other
  href: https://artifacts.apis.io/spinncloud/hosts/spinncloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spinncloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/spinncloud/vendors/spinncloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spinncloud-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spinncloud/security/spinncloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinncloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spinncloud.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sparxity.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.spinncloud.com/privacy/
coverage:
  checked: '2026-11-24'
  detail: SpiNNcloud sells AI chip hardware; spinncloud.com 301s to sparxity.ai marketing and dev.spinncloud.com is a brochure site, with no OpenAPI, GraphQL, MCP, agent card or developer docs on api.spinncloud.com, api.sparxity.ai or either site.
  evidence:
  - status: 200
    url: https://spinncloud.com/
  - status: 200
    url: https://dev.spinncloud.com/
  - status: 200
    url: https://www.sparxity.ai/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: SpiNNcloud is a hardware company building brain-inspired, dynamically sparse AI compute (chip architecture descended from the SpiNNaker neuromorphic platform), surfaced via the apidays Paris 2026 harvest. Its spinncloud.com domain now redirects to sparxity.ai ('Compute only what matters'), which does not name SpiNNcloud; dev.spinncloud.com still carries the SpiNNcloud brand with chip-architecture, energy-efficiency and careers pages. No public API, SDK, MCP server or developer documentation was found.
image: https://cdn.sanity.io/images/hhr1numx/production/ba955e3d46f83187cdac9caf0c3bd5768ffe4cb6-1200x630.jpg?w=1200&h=630&fit=max&auto=format
layout: provider
modified: '2026-11-24'
name: SpiNNcloud
nav: Providers
network: true
overview: 'SpiNNcloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Artificial Intelligence, Neuromorphic Computing, and Semiconductors.


  SpiNNcloud''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SpiNNcloud Domain Security
  slug: spinncloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spinncloud
tags:
- Company
- Hardware
- Artificial Intelligence
- Neuromorphic Computing
- Semiconductors
- AI Infrastructure
website: https://spinncloud.com/
---
