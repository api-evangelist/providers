---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hiro MCP provides search and documentation retrieval tools for the Hiro platform.
  name: Hiro MCP
  slug: hiro-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/hirosecure-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hirosecure-com/plans/hirosecure-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirosecure-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hirosecure-com/llms/hirosecure-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirosecure-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hirosecure-com/a2a/hirosecure-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hirosecure-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/hirosecure-com/mcp/hirosecure-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hirosecure-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hirosecure-com/mcp/hirosecure-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hirosecure-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hirosecure-com/well-known/hirosecure-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirosecure-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirosecure-com/hosts/hirosecure-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirosecure-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirosecure-com/vendors/hirosecure-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirosecure-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirosecure.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirosecure.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hirosecure.com/quickstart
- group: auth
  href: https://artifacts.apis.io/hirosecure-com/security/hirosecure-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirosecure-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirosecure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hirosecure.com/platform/autonomy
- group: commercial
  title: ''
  type: Pricing
  url: https://hirosecure.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.hirosecure.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.hirosecure.com
- group: commercial
  href: https://artifacts.apis.io/hirosecure-com/terms/hirosecure-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hirosecure-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hirosecure-com/privacy/hirosecure-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hirosecure-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hirosecure-com/eligibility/hirosecure-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hirosecure-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hirosecure.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hirosecure.com/.well-known/skills/index.json
created: '2026-10-30'
description: Hiro provides an agentic security platform that automates remediation of compliance gaps, vulnerability fixes, and access reviews. By integrating with existing security tools, Hiro agents generate pull requests, run tests, and deploy changes, offering SOC 2 implementation and a $500/month trial. The service emphasizes autonomous, audit‑ready evidence and supports enterprise security programs.
image: https://hirosecure.com/hiro-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.hirosecure.com.
  name: hirosecure-com MCP Server
  slug: hirosecure-com-mcp-yml
modified: '2026-10-30'
name: hirosecure-com
nav: Providers
network: true
overview: 'hirosecure-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Automation, DevOps, Compliance, and Artificial Intelligence.


  hirosecure-com''s developer surface includes getting-started guide, documentation, pricing, signup flow, and 19 more developer resources.'
plans:
- name: hirosecure-com Plans Pricing
  plan_count: 3
  slug: hirosecure-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: hirosecure-com Rate Limits
  slug: hirosecure-com-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirosecure-com/hirosecure-com-2026-11-03T133405.png
security:
- kind: authentication
  name: hirosecure-com Authentication
  slug: hirosecure-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: hirosecure-com Domain Security
  slug: hirosecure-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hirosecure-com
tags:
- Security
- Automation
- DevOps
- Compliance
- Artificial Intelligence
website: https://hirosecure.com/
---
