---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    mcp_server: platform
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/shonanfarm-com/mcp/shonanfarm-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/shonanfarm-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shonanfarm-com/llms/shonanfarm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shonanfarm-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shonanfarm-com/hosts/shonanfarm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shonanfarm-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shonanfarm.com/home/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://shonanfarm.com/
- group: auth
  href: https://artifacts.apis.io/shonanfarm-com/security/shonanfarm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shonanfarm-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/shonanfarm-com/privacy/shonanfarm-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shonanfarm-com-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: The website https://shonanfarm.com/ is a bike shop with no API documentation or contracts.
  evidence:
  - status: 404
    url: https://shonanfarm.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-10-30'
description: 'shonanfarm-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-30'
name: shonanfarm-com
nav: Providers
network: true
overview: shonanfarm-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company and Placeholder.
plans:
- name: shonanfarm-com Plans Pricing
  plan_count: 0
  slug: shonanfarm-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: shonanfarm-com Rate Limits
  slug: shonanfarm-com-rate-limits
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.85
  coverage:
    artifact_dirs: 23
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 38.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    conformance: unknown
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shonanfarm-com/shonanfarm-com-2026-11-03T143151.png
security:
- kind: authentication
  name: shonanfarm-com Authentication
  slug: shonanfarm-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: shonanfarm-com Domain Security
  slug: shonanfarm-com-domain-security
  summary_line: TLSv1.3
slug: shonanfarm-com
tags:
- Company
- Placeholder
website: https://shonanfarm.com/
---
