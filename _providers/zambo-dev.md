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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: zambo-dev Agentic Access
  operation_count: 43
  slug: zambo-dev-agentic-access
  summary_line: 43 operations · 16 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://zambo.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Full endpoint catalog
  name: zambo-dev Capabilities API
  slug: zambo-dev-capabilities-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  description: The Day Pass API from zambo-dev — 1 operation(s) for day pass.
  name: zambo-dev Day Pass API
  slug: zambo-dev-day-pass-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Agent and capability discovery, routing, traction data
  name: zambo-dev Discovery API
  slug: zambo-dev-discovery-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Crawl telemetry and discoverability endpoints
  name: zambo-dev GEO API
  slug: zambo-dev-geo-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  description: The Handover API from zambo-dev — 6 operation(s) for handover.
  name: zambo-dev Handover API
  slug: zambo-dev-handover-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  description: AI code audit with Provibe Score
  name: zambo-dev Provibe Code API
  slug: zambo-dev-provibecode-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  description: The Today API from zambo-dev — 3 operation(s) for today.
  name: zambo-dev Today API
  slug: zambo-dev-today-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Universal routing endpoint - one call, all products
  name: zambo-dev Universal API
  slug: zambo-dev-universal-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  description: The Zambo API from zambo-dev — 1 operation(s) for zambo.
  name: zambo-dev Zambo API
  slug: zambo-dev-zambo-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Agent Evolution Engine - swarm wisdom sparks
  name: zambo-dev ZAMBOT API
  slug: zambo-dev-zambot-api
- baseURL: https://zambo.dev
  baseurl_source: declared
  description: Opportunity scanner and builder intelligence
  name: zambo-dev ZAMBRO API
  slug: zambo-dev-zambro-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/zambo-dev/agentic-access/zambo-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zambo-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zambo-dev/plans/zambo-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zambo-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zambo-dev/rules/zambo-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/zambo-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/zambo-dev/json-ld/zambo-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zambo-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/zambo-dev/vocabulary/zambo-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zambo-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zambo-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zambo-dev/data-model/zambo-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zambo-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/zambo-dev/cli/zambo-dev-cli.yml
  title: ''
  type: CLI
  url: cli/zambo-dev-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zambo.dev/security
- group: design
  href: https://artifacts.apis.io/zambo-dev/lifecycle/zambo-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zambo-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zambo-dev/errors/zambo-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zambo-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zambo-dev/conformance/zambo-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zambo-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zambo-dev/llms/zambo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zambo-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/zambo-dev/a2a/zambo-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zambo-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zambo-dev/mcp/zambo-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zambo-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zambo-dev/well-known/zambo-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zambo-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/zambo-dev/well-known/zambo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zambo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/zambo-dev/hosts/zambo-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zambo-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/zambo-dev/packages/zambo-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/zambo-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/zambo-dev/packages/zambo-dev-packages.yml
  title: ''
  type: Packages
  url: packages/zambo-dev-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://zambo.dev/status/
- group: auth
  title: ''
  type: Security
  url: https://zambo.dev/security/
- group: company
  title: ''
  type: Newsroom
  url: https://zambo.dev/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zambo.dev/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://zambo.dev/changelog/
- group: auth
  href: https://artifacts.apis.io/zambo-dev/security/zambo-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zambo-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zambo-dev/security/zambo-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zambo-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zambo-dev/security/zambo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zambo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zambo.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://zambo.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://zambo.dev/api
- group: operate
  title: ''
  type: Support
  url: https://zambo.dev/support
- group: company
  title: ''
  type: Blog
  url: https://zambo.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zambo.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zambo.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zambo.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/zambo-dev/terms/zambo-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zambo-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zambo-dev/privacy/zambo-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zambo-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zambo-dev/eligibility/zambo-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zambo-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zambo-dev/ai-preferences/zambo-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zambo-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zambo-dev/data-license/zambo-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zambo-dev-data-license.yml
created: '2026-10-30'
description: Zambo provides a verifiable work layer for AI, offering a hosted MCP server with no API key, 153 live tools, and a verifiable AER-1 receipt for every job. Founded by Brennan Zambo, the platform aims to simplify AI tool integration, ensure data provenance, and enable secure, auditable workflows for developers and enterprises alike.
finops:
- has_sources: true
  method: derived
  name: zambo-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: zambo-dev-finops
  template: false
image: https://zambo.dev/images/og-founder.png
jsonld:
- class_count: 1
  name: Zambo Dev Context
  property_count: 7
  slug: zambo-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at zambo.dev.
  name: zambo-dev MCP Server
  slug: zambo-dev-mcp-yml
modified: '2026-10-30'
name: zambo-dev
nav: Providers
network: true
overview: 'zambo-dev publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Capabilities API, Day Pass API, Discovery API, and 8 more. Tagged areas include Artificial Intelligence, MCP, Platform, AI Tools, and Verifiable Receipts.


  The zambo-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  zambo-dev''s developer surface includes CLI, changelog, documentation, API reference, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: zambo-dev Plans Pricing
  plan_count: 4
  slug: zambo-dev-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: zambo-dev API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 8
  slug: zambo-dev-rules
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.39
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 66.0
    discoverability: 86.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zambo-dev/zambo-dev-2026-11-03T150412.png
security:
- kind: authentication
  name: zambo-dev Authentication
  slug: zambo-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: zambo-dev Domain Security
  slug: zambo-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: zambo-dev Vulnerability Disclosure
  slug: zambo-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: zambo-dev Trust Center
  slug: zambo-dev-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: capability-search
  slug: zambo-dev-capability-search
slug: zambo-dev
tags:
- Artificial Intelligence
- MCP
- Platform
- AI Tools
- Verifiable Receipts
- Cross‑AI Continuity
website: https://zambo.dev/
---
