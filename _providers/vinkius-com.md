---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API behind the AI Connect SDK: application users, connector connections, write-only credentials, connection tokens, catalog and marketplace search, plus the execution plane for capabilities. Auth'
  name: Vinkius API
  slug: vinkius-api
- description: 'The hosted MCP data plane. Every connector is a remote MCP server at https://edge.vinkius.com/{connection_token}/mcp; the host also serves OAuth 2 authorization-server and protected-resource metadata '
  name: Vinkius Edge MCP
  slug: vinkius-edge-mcp
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/vinkius-com/rate-limits/vinkius-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vinkius-com-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://vinkius.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://vinkius.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/vinkius-com/security/vinkius-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinkius-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vinkius.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vinkius.com/en/build-with-vinkius
- group: docs
  title: ''
  type: Documentation
  url: https://vinkius.com/learn/en
- group: commercial
  title: ''
  type: Pricing
  url: https://vinkius.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.vinkius.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vinkius.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vinkius.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vinkius-labs
- group: operate
  title: ''
  type: Support
  url: https://github.com/vinkius-labs/vinkius-issues
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://vinkius.com/legal/service-level-agreement
- group: agent
  href: https://artifacts.apis.io/vinkius-com/llms/vinkius-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vinkius-com-llms.txt
- group: build
  href: https://artifacts.apis.io/vinkius-com/packages/vinkius-com-packages.yml
  title: ''
  type: Packages
  url: packages/vinkius-com-packages.yml
- group: build
  href: https://artifacts.apis.io/vinkius-com/packages/vinkius-com-packages.yml
  title: ''
  type: SDKs
  url: packages/vinkius-com-packages.yml
- group: build
  href: https://artifacts.apis.io/vinkius-com/cli/vinkius-com-cli.yml
  title: ''
  type: CLI
  url: cli/vinkius-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/vinkius-com/well-known/vinkius-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vinkius-com-well-known.yml
- group: design
  href: https://artifacts.apis.io/vinkius-com/conformance/vinkius-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vinkius-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/vinkius-com/lifecycle/vinkius-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vinkius-com-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/vinkius-com/plans/vinkius-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vinkius-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vinkius-com/security/vinkius-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinkius-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinkius-com/security/vinkius-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vinkius-com-vulnerability-disclosure.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://vinkius.com/legal/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://vinkius.com/legal/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vinkius.com/legal/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://vinkius.com/legal/subprocessors
- group: other
  href: https://artifacts.apis.io/vinkius-com/regulatory/vinkius-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/vinkius-com-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/vinkius-com/terms/vinkius-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vinkius-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vinkius-com/privacy/vinkius-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vinkius-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vinkius-com/eligibility/vinkius-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vinkius-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vinkius-com/ai-preferences/vinkius-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vinkius-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vinkius-labs/mcpfusion
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vinkius-labs/laravel-vurb
created: '2026-09-20'
description: 'Vinkius is an AI connectivity cloud: a managed catalog of thousands of hosted Model Context Protocol (MCP) Connectors that AI agents call through one URL per connector, working in ChatGPT, Claude, Gemini, Cursor and other MCP clients. Connectors run in a sealed sandbox on the Vinkius Edge (edge.vinkius.com) with credential encryption, governance policies, audit trails, spend controls and log streaming. Developers build on it with the AI Connect SDK (@vinkius/connect) over the Vinkius API (api.vinkius.com), and publish their own connectors with the open source MCP Fusion TypeScript framework.'
finops:
- has_sources: true
  method: derived
  name: Vinkius Finops
  primary_unit: subscription
  service_category: ''
  slug: vinkius-com-finops
  template: false
image: https://vinkius.com/og/logo-512.png
layout: provider
mcp_servers:
- description: 'Vinkius IS an MCP platform - every Connector in its catalog (9,258 connectors / 63,093 capabilities per llms.txt on 2026-09-20) is a hosted remote MCP server on the Vinkius Edge, addressed by one URL '
  name: Vinkius MCP Server
  slug: vinkius-edge
modified: '2026-10-06'
name: Vinkius
nav: Providers
network: true
overview: 'Vinkius is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Integration, and Connectors.


  Vinkius'' developer surface includes engineering blog, documentation, pricing, signup flow, support, CLI, and 29 more developer resources.'
plans:
- name: Vinkius Plans Pricing
  plan_count: 5
  slug: vinkius-com-plans-pricing
- name: Vinkius Price Estimates
  plan_count: 0
  slug: vinkius-com-price-estimates
random_paper: 21
rate_limits:
- limit_count: 0
  name: Vinkius Rate Limits
  slug: vinkius-com-rate-limits
scopes:
- name: Vinkius Scopes
  scope_count: 2
  slug: vinkius-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 15.1
      score: 55.0
      weight: 0.15
    base: 43.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.05
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 78.4
    discoverability: 68.3
    operational_transparency: 33.3
  previous_composite: 49.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vinkius-com/vinkius-com-2026-10-11T133008.png
security:
- kind: authentication
  name: Vinkius Authentication
  slug: vinkius-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Vinkius Domain Security
  slug: vinkius-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vinkius Vulnerability Disclosure
  slug: vinkius-com-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: vinkius-com
tags:
- Company
- MCP
- AI Agents
- Integration
- Connectors
- AI Governance
- Developer Tools
- Agent-Native
website: https://vinkius.com/
---
