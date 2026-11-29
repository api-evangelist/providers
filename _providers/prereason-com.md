---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: prereason-com Agentic Access
  operation_count: 59
  slug: prereason-com-agentic-access
  summary_line: 59 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.prereason.com
  baseurl_source: declared
  description: How an agent with no key gets one from inside its own session. The agent creates a claim, shows one link to the human who owns it, and polls until the human has signed in and approved; the key it then
  name: prereason-com Agent access API
  slug: prereason-com-agent-access-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  conformant_ops: 0
  description: One listed company's briefing bought per call, whole or one block at a time, for a company of a market that is live. A key reads the same briefing through GET /api/context when its plan reaches the ma
  name: prereason-com Company Briefings API
  slug: prereason-com-company-briefings-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  conformant_ops: 1
  description: Briefing-based context endpoints. The primary way to consume PreReason data. Each briefing bundles related metrics with trend analysis and confidence scores.
  name: prereason-com Context API
  slug: prereason-com-context-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  conformant_ops: 1
  description: Individual metric data with trend analysis and interpretation
  name: prereason-com Metrics API
  slug: prereason-com-metrics-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  description: Convenience aliases that forward to context briefings. Same auth, same response. Use these for quick access or human-friendly URLs.
  name: prereason-com Short URLs API
  slug: prereason-com-short-urls-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  description: Health, status, and version endpoints
  name: prereason-com System API
  slug: prereason-com-system-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  description: 'Per-company corporate Bitcoin treasury holdings with provenance. The btc.treasury briefing interprets and ranks the top holders; these endpoints are the lookup surface for every tracked company, with '
  name: prereason-com Treasury Holdings API
  slug: prereason-com-treasury-holdings-api
- baseURL: https://api.prereason.com
  baseurl_source: declared
  description: 'Change events, pushed by webhook to an account''s registered addresses or read from the feed. What changed since a cursor: a live briefing''s state label, a tracked release, and, for the companies a rea'
  name: prereason-com Webhooks API
  slug: prereason-com-webhooks-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/prereason-com/agentic-access/prereason-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prereason-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prereason-com/rate-limits/prereason-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prereason-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prereason-com/plans/prereason-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prereason-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prereason-com/rules/prereason-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prereason-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prereason-com/json-ld/prereason-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prereason-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/prereason-com/vocabulary/prereason-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prereason-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prereason-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prereason-com/data-model/prereason-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prereason-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/prereason-com/security/prereason-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/prereason-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prereason-com/authentication/prereason-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prereason-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/prereason-com/errors/prereason-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prereason-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prereason-com/conformance/prereason-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prereason-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prereason-com/llms/prereason-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prereason-com-llms.txt
- group: other
  href: https://artifacts.apis.io/prereason-com/a2a/prereason-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prereason-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prereason-com/mcp/prereason-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prereason-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/prereason-com/well-known/prereason-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prereason-com-security.txt
- group: auth
  href: https://artifacts.apis.io/prereason-com/well-known/prereason-com-prereason-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prereason-com-prereason-security.txt
- group: auth
  href: https://artifacts.apis.io/prereason-com/well-known/prereason-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prereason-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/prereason-com/well-known/prereason-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prereason-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prereason-com/hosts/prereason-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prereason-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prereason-com/vendors/prereason-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prereason-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/prereason-com/packages/prereason-com-packages.yml
  title: ''
  type: SDKs
  url: packages/prereason-com-packages.yml
- group: build
  href: https://artifacts.apis.io/prereason-com/packages/prereason-com-packages.yml
  title: ''
  type: Packages
  url: packages/prereason-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/prereason-com/security/prereason-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prereason-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prereason-com/security/prereason-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prereason-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prereason.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.prereason.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.prereason.com/api/openapi/spec.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prereason.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.prereason.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prereason.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prereason.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PreReason
- group: commercial
  href: https://artifacts.apis.io/prereason-com/terms/prereason-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prereason-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prereason-com/privacy/prereason-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prereason-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prereason-com/eligibility/prereason-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prereason-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prereason-com/ai-preferences/prereason-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prereason-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prereason-com/data-license/prereason-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prereason-com-data-license.yml
created: '2026-10-31'
description: PreReason provides a Financial Market Context API and MCP server designed for AI agents. It delivers macroeconomic, rates, bonds, FX, commodities, company and Bitcoin data in a single briefing, including interpreted trends, momentum, percentile rankings, cross‑asset correlations and regime classification. Each figure is dated, sourced, and available as markdown or JSON, enabling seamless integration with LLMs and agent frameworks.
finops:
- has_sources: true
  method: derived
  name: prereason-com Finops
  primary_unit: ''
  service_category: ''
  slug: prereason-com-finops
  template: true
image: https://www.prereason.com/og/home.png?v=6
json_schemas:
- name: MetricData
  property_count: 15
  slug: prereason-com-metric-data
- name: MetricLateRelease
  property_count: 13
  slug: prereason-com-metric-late-release
- name: MetricLatestReading
  property_count: 12
  slug: prereason-com-metric-latest-reading
- name: MetricListResponse
  property_count: 6
  slug: prereason-com-metric-list-response
jsonld:
- class_count: 8
  name: Prereason Com Context
  property_count: 55
  slug: prereason-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.prereason.com.
  name: prereason-com MCP Server
  slug: prereason-com-mcp-yml
modified: '2026-10-31'
name: prereason-com
nav: Providers
network: true
overview: 'prereason-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent access API, Company Briefings API, Context API, and 5 more. Tagged areas include Finance, Markets, Artificial Intelligence, Data, and MCP.


  The prereason-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  prereason-com''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 33 more developer resources.'
plans:
- name: prereason-com Plans Pricing
  plan_count: 5
  slug: prereason-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 8
  name: prereason-com Rate Limits
  slug: prereason-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: prereason-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: prereason-com-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.84
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 42.1
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prereason-com/prereason-com-2026-11-03T141442.png
security:
- kind: authentication
  name: prereason-com Authentication
  slug: prereason-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: prereason-com Domain Security
  slug: prereason-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: prereason-com Vulnerability Disclosure
  slug: prereason-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: get-briefing-by-id
  slug: get-briefing-by-id
- name: get-health
  slug: get-health
- name: list-briefings
  slug: list-briefings
slug: prereason-com
tags:
- Finance
- Markets
- Artificial Intelligence
- Data
- MCP
website: https://prereason.com/
---
