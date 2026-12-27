---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lasso Security Agentic Access
  operation_count: 2
  slug: lasso-security-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://server.lasso.security/gateway/v3
  baseurl_source: declared
  description: The Classify API from Lasso Security — 2 operation(s) for classify.
  name: Lasso Security Classify API
  slug: lasso-security-classify-api
artifact_total: 12
collections:
- collection_type: open
  name: Lasso Security / Threat Detection Classify API
  slug: open-lasso-security-classify-api
- collection_type: open
  name: Lasso Security / Threat Detection Classify Masking API
  slug: open-lasso-security-masking-api
- collection_type: open
  name: Lasso Security Classify / Threat Detection API
  slug: open-lasso-security
common:
- group: other
  href: https://artifacts.apis.io/lasso-security/capabilities/lasso-security-capability-edges.yml
  title: Lasso Security Business Capability Map
  type: CapabilityMap
  url: capabilities/lasso-security-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lasso-security/agentic-access/lasso-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lasso-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lasso-security/security/lasso-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lasso-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lasso-security/authentication/lasso-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lasso-security-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lasso-security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lasso-security
- group: company
  title: ''
  type: Website
  url: https://www.lasso.security/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lasso.security/platform/lasso-for-applications
- group: commercial
  href: https://artifacts.apis.io/lasso-security/plans/lasso-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lasso-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lasso-security/rate-limits/lasso-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lasso-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lasso-security/finops/lasso-security-finops.yml
  title: ''
  type: FinOps
  url: finops/lasso-security-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lasso.security/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lasso-security/claude-hooks
created: '2026-06-20'
description: Lasso Security is a GenAI security platform that protects every LLM and AI agent touchpoint. Its Deputy gateway inspects LLM and MCP traffic in real time, and the Classify / Threat Detection API scores prompts and completions for prompt injection, jailbreaks, PII, and harmful content, returning structured BLOCK / WARN / AUTO_MASKING findings.
finops:
- has_sources: true
  method: generated
  name: Lasso Security Finops
  primary_unit: ''
  service_category: Security
  slug: lasso-security-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lasso-security.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lasso.security over HTTP.
  name: Lasso Security MCP Server
  slug: lasso-security
modified: '2026-06-20'
name: Lasso Security
nav: Providers
network: true
overview: 'Lasso Security publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Classify API. Tagged areas include Artificial Intelligence, LLM, GenAI Security, Prompt Injection, and Guardrails.


  The Lasso Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Lasso Security''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Lasso Security Plans Pricing
  plan_count: 3
  slug: lasso-security-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Lasso Security Rate Limits
  slug: lasso-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Lasso Security API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 1
  slug: lasso-security-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.0
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lasso-security/lasso-security-2026-06-20T184320.png
security:
- kind: authentication
  name: Lasso Security Authentication
  slug: lasso-security-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lasso Security Domain Security
  slug: lasso-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lasso-security
tags:
- Artificial Intelligence
- LLM
- GenAI Security
- Prompt Injection
- Guardrails
- MCP
website: https://www.lasso.security/
---
