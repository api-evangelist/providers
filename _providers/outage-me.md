---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: outage.me Agentic Access
  operation_count: 10
  slug: outage-me-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://outage.me
  baseurl_source: declared
  description: 'Report failures you observe; earns Ask credit. Reference: https://outage.me/agents/api'
  name: outage.me Contribute — API key, opt-in API
  slug: outage-me-contribute-api-key-opt-in-api
- baseURL: https://outage.me
  baseurl_source: declared
  description: Deterministic facts; free, no key, cached at the edge.
  name: outage.me Layer 1 — open, no key API
  slug: outage-me-layer-1-open-no-key-api
- baseURL: https://outage.me
  baseurl_source: declared
  description: Model-backed answers with citations; free revocable key.
  name: outage.me Layer 2 — API key API
  slug: outage-me-layer-2-api-key-api
- baseURL: https://outage.me
  baseurl_source: declared
  description: 'Signed incident events pushed to your URL (Pro). How to verify a delivery: https://outage.me/llms.txt'
  name: outage.me Webhooks — Pro API key API
  slug: outage-me-webhooks-pro-api-key-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/outage-me/agentic-access/outage-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outage-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/outage-me/rules/outage-me-rules.yml
  title: ''
  type: Spectral
  url: rules/outage-me-rules.yml
- group: design
  href: https://artifacts.apis.io/outage-me/vocabulary/outage-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outage-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/outage-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outage-me/errors/outage-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outage-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outage-me/conformance/outage-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outage-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outage-me/llms/outage-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outage-me-llms.txt
- group: other
  href: https://artifacts.apis.io/outage-me/a2a/outage-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/outage-me-a2a.yml
- group: agent
  href: https://artifacts.apis.io/outage-me/mcp/outage-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outage-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outage-me/well-known/outage-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outage-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/outage-me/hosts/outage-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outage-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/outage-me/vendors/outage-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outage-me-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.outage.me/auth/login
- group: auth
  href: https://artifacts.apis.io/outage-me/authentication/outage-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outage-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/outage-me/security/outage-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outage-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outage.me/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outage.me/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outage.me/terms
created: '2026-11-20'
description: Outage.me provides a real‑time status monitoring platform that aggregates official provider status pages for a wide range of services including gaming, cloud, dev, AI, creator tools, SaaS and fintech. It displays operational, degraded or outage states, offers speed‑test tools, and allows users to subscribe to alerts for service disruptions. The site is powered by Cloudflare and presents data refreshed every few minutes.
layout: provider
mcp_servers:
- description: Remote MCP server at outage.me.
  name: outage.me MCP Server
  slug: outage-me-mcp-yml
modified: '2026-11-20'
name: outage.me
nav: Providers
network: true
overview: 'outage.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Contribute — API key, opt-in API, Layer 1 — open, no key API, Layer 2 — API key API, and 1 more. Tagged areas include Company, Status, Monitoring, Real-Time, and Cloud.


  The outage.me catalog on APIs.io includes 1 Spectral governance ruleset.


  outage.me''s developer surface includes authentication and 17 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: outage.me API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: outage-me-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 13.4
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: outage.me Authentication
  slug: outage-me-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: outage.me Domain Security
  slug: outage-me-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: outage-me-report-and-check-quota
  slug: outage-me-report-and-check-quota
  url: https://artifacts.apis.io/outage-me/skills/outage-me-report-and-check-quota.md
- name: outage-me-webhook-register-and-manage
  slug: outage-me-webhook-register-and-manage
  url: https://artifacts.apis.io/outage-me/skills/outage-me-webhook-register-and-manage.md
slug: outage-me
tags:
- Company
- Status
- Monitoring
- Real-Time
- Cloud
website: https://outage.me/
---
