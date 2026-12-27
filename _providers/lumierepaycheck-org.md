---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Lumière PayCheck Agentic Access
  operation_count: 16
  slug: lumierepaycheck-org-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://lumierepaycheck.org
  baseurl_source: declared
  description: Alerts when an endpoint changes
  name: Lumière PayCheck Monitoring API
  slug: lumierepaycheck-org-monitoring-api
- baseURL: https://lumierepaycheck.org
  baseurl_source: declared
  description: Checks before an agent pays
  name: Lumière PayCheck Security API
  slug: lumierepaycheck-org-security-api
- baseURL: https://lumierepaycheck.org
  baseurl_source: declared
  description: Trust grades for x402 endpoints
  name: Lumière PayCheck Trust API
  slug: lumierepaycheck-org-trust-api
artifact_total: 14
asyncapis:
- description: ''
  name: Lumierepaycheck Org Webhooks
  slug: lumierepaycheck-org-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lumierepaycheck-org/capabilities/lumierepaycheck-org-capability-edges.yml
  title: Lumière PayCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/lumierepaycheck-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumierepaycheck-org/agentic-access/lumierepaycheck-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumierepaycheck-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lumierepaycheck-org/plans/lumierepaycheck-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumierepaycheck-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumierepaycheck-org/rules/lumierepaycheck-org-rules.yml
  title: ''
  type: Spectral
  url: rules/lumierepaycheck-org-rules.yml
- group: design
  href: https://artifacts.apis.io/lumierepaycheck-org/vocabulary/lumierepaycheck-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumierepaycheck-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumierepaycheck-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumierepaycheck-org/asyncapi/lumierepaycheck-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lumierepaycheck-org-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/lumierepaycheck-org/authentication/lumierepaycheck-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumierepaycheck-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/lumierepaycheck-org/errors/lumierepaycheck-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumierepaycheck-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumierepaycheck-org/conformance/lumierepaycheck-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumierepaycheck-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumierepaycheck-org/llms/lumierepaycheck-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumierepaycheck-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumierepaycheck-org/mcp/lumierepaycheck-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lumierepaycheck-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lumierepaycheck-org/well-known/lumierepaycheck-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumierepaycheck-org-security.txt
- group: auth
  href: https://artifacts.apis.io/lumierepaycheck-org/well-known/lumierepaycheck-org-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumierepaycheck-org-agents-security.txt
- group: agent
  href: https://artifacts.apis.io/lumierepaycheck-org/well-known/lumierepaycheck-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumierepaycheck-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumierepaycheck-org/hosts/lumierepaycheck-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumierepaycheck-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumierepaycheck-org/vendors/lumierepaycheck-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumierepaycheck-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumierepaycheck.org/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://lumierepaycheck.org/status
- group: auth
  title: ''
  type: Security
  url: https://lumierepaycheck.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumierepaycheck.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lumierepaycheck.org/docs/pricing
- group: start
  title: ''
  type: Login
  url: https://agents.lumierepaycheck.org/login
- group: docs
  title: ''
  type: Documentation
  url: https://lumierepaycheck.org/docs
- group: company
  title: ''
  type: Blog
  url: https://lumierepaycheck.org/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://lumierepaycheck.org/setup
- group: auth
  href: https://artifacts.apis.io/lumierepaycheck-org/security/lumierepaycheck-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lumierepaycheck-org-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lumierepaycheck-org/security/lumierepaycheck-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumierepaycheck-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumierepaycheck-org/security/lumierepaycheck-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumierepaycheck-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumierepaycheck.org/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lumierepaycheck.org/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Lumière PayCheck provides AI‑driven agents that automatically pay for API usage on behalf of users by verifying x402 payment endpoints before transactions. The platform monitors over 138,000 endpoints, offering agents for invoice chasing, quote follow‑up, missed‑call handling, paperwork collection, receipt management, and review requests. It integrates with accounting tools like QuickBooks and offers free API keys for testing. Pricing starts at $200 per month with optional setup fees.
image: https://lumierepaycheck.org/brand/og-image-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at lumierepaycheck.org.
  name: Lumière PayCheck MCP Server
  slug: lumierepaycheck-org-mcp-yml
modified: '2026-11-17'
name: Lumière PayCheck
nav: Providers
network: true
overview: 'Lumière PayCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Monitoring API, Security API, and Trust API. Tagged areas include Artificial Intelligence, Payments, Automation, and Agents.


  The Lumière PayCheck catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lumière PayCheck''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 26 more developer resources.'
plans:
- name: Lumière PayCheck Plans Pricing
  plan_count: 3
  slug: lumierepaycheck-org-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Lumière PayCheck API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: lumierepaycheck-org-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 19.5
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 53.7
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumierepaycheck-org/lumierepaycheck-org-2026-12-08T225530.png
security:
- kind: authentication
  name: Lumière PayCheck Authentication
  slug: lumierepaycheck-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lumière PayCheck Domain Security
  slug: lumierepaycheck-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lumière PayCheck Vulnerability Disclosure
  slug: lumierepaycheck-org-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lumière PayCheck Trust Center
  slug: lumierepaycheck-org-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: lumierepaycheck-org-check-payment-flow
  slug: lumierepaycheck-org-check-payment-flow
  url: https://artifacts.apis.io/lumierepaycheck-org/skills/lumierepaycheck-org-check-payment-flow.md
- name: lumierepaycheck-org-report-trust-outcome
  slug: lumierepaycheck-org-report-trust-outcome
  url: https://artifacts.apis.io/lumierepaycheck-org/skills/lumierepaycheck-org-report-trust-outcome.md
slug: lumierepaycheck-org
tags:
- Artificial Intelligence
- Payments
- Automation
- Agents
website: https://lumierepaycheck.org/
---
