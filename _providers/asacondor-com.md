---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ASA Condor provides tools to compute break-even CPA for Apple Search Ads and manage campaigns.
  name: ASA Condor API
  slug: asa-condor-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/asacondor-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/asacondor-com/mcp/asacondor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asacondor-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asacondor-com/well-known/asacondor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asacondor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/asacondor-com/hosts/asacondor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asacondor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/asacondor-com/vendors/asacondor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asacondor-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asacondor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asacondor.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://asacondor.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://asacondor.com/media/country-test.mp4
- group: company
  title: ''
  type: Blog
  url: https://asacondor.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.asacondor.com/
- group: auth
  href: https://artifacts.apis.io/asacondor-com/security/asacondor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asacondor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asacondor.com/
- group: commercial
  href: https://artifacts.apis.io/asacondor-com/terms/asacondor-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asacondor-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asacondor-com/privacy/asacondor-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asacondor-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asacondor-com/eligibility/asacondor-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asacondor-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asacondor-com/ai-preferences/asacondor-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asacondor-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: API endpoints require authentication and return 401, preventing access to contract.
  evidence:
  - status: 401
    url: https://app.asacondor.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-01'
description: 'asacondor-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://asacondor.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.asacondor.com.
  name: asacondor-com MCP Server
  slug: asacondor-com-mcp-yml
modified: '2026-11-01'
name: asacondor-com
nav: Providers
network: true
overview: 'asacondor-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  asacondor-com''s developer surface includes pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: asacondor-com Plans Pricing
  plan_count: 0
  slug: asacondor-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: asacondor-com Rate Limits
  slug: asacondor-com-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.59
  coverage:
    artifact_dirs: 26
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 45.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asacondor-com/asacondor-com-2026-12-08T192912.png
security:
- kind: authentication
  name: asacondor-com Authentication
  slug: asacondor-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: asacondor-com Domain Security
  slug: asacondor-com-domain-security
  summary_line: TLSv1.3
slug: asacondor-com
tags:
- Company
website: https://asacondor.com/
---
