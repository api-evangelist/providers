---
access_model:
  confidence: high
  label: Free tier plus 14-day paid trial
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - https://www.flint.com/pricing
  - plans/flint-plans-pricing.yml
  - authentication
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Flint Agentic Access
  operation_count: 2
  slug: flint-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.tryflint.com/api/v1
  baseurl_source: declared
  description: Start and monitor background AI agent tasks on a Flint site.
  name: Flint Agent Tasks API
  phrasing_intents:
  - id: createAgentTask
    intent: Run an AI agent task on a site
    question: How do I get an AI agent to modify my site from a prompt?
  - id: getAgentTask
    intent: Check an agent task's status
    question: Has my agent task finished running?
  phrasing_ops: 2
  slug: flint-agent-tasks-api
- description: Flint's official hosted remote MCP server. Four tools — list_sites, run_background_agent, check_background_agent_status and publish_site — let an MCP client discover Flint sites, run background design
  name: Flint MCP Server
  slug: flint-mcp-server
artifact_total: 19
asyncapis:
- description: ''
  name: Flint Webhooks
  slug: flint-webhooks
collections:
- collection_type: open
  name: Flint Agent Tasks API
  slug: open-flint-agent-tasks-api
common:
- group: other
  href: https://artifacts.apis.io/flint/capabilities/flint-capability-edges.yml
  title: Flint Business Capability Map
  type: CapabilityMap
  url: capabilities/flint-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/tryflint/claude-code-plugin/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/flint/overlays/flint-agent-tasks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flint-agent-tasks-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/flint/security/flint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flint-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flint/agentic-access/flint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flint-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.flint.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.flint.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.flint.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.flint.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flint.com/docs/guides/flint-mcp-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flint.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.flint.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.tryflint.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.tryflint.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flint.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flint.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/flint/mcp/flint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flint-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flint/authentication/flint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flint-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flint/scopes/flint-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flint-scopes.yml
- group: design
  href: https://artifacts.apis.io/flint/asyncapi/flint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flint-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flint/conventions/flint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flint-conventions.yml
- group: design
  href: https://artifacts.apis.io/flint/lifecycle/flint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flint-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flint/errors/flint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flint/conformance/flint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flint-conformance.yml
- group: design
  href: https://artifacts.apis.io/flint/data-model/flint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flint-data-model.yml
- group: agent
  href: https://artifacts.apis.io/flint/well-known/flint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flint-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flint/well-known/flint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flint-security.txt
- group: auth
  href: https://artifacts.apis.io/flint/security/flint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flint-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.flint.com/security/vdp
- group: auth
  href: https://artifacts.apis.io/flint/security/flint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flint-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/flint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flint/llms/flint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flint-llms.txt
- group: build
  href: https://artifacts.apis.io/flint/mcp/flint-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flint-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/flint/packages/flint-packages.yml
  title: ''
  type: Packages
  url: packages/flint-packages.yml
- group: commercial
  href: https://artifacts.apis.io/flint/plans/flint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flint/rate-limits/flint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flint-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/flint/changelog/flint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flint-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.flint.com/status
- group: operate
  title: ''
  type: SLA
  url: https://www.flint.com/docs/slas
- group: auth
  title: ''
  type: Compliance
  url: https://www.flint.com/docs/data-residency-gdpr
- group: operate
  title: ''
  type: Support
  url: https://www.flint.com/contact-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tryflint
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/tryflint/claude-code-plugin
- group: docs
  title: ''
  type: Guides
  url: https://www.flint.com/docs/guides
- group: operate
  title: ''
  type: FAQ
  url: https://www.flint.com/docs/faq
- group: company
  title: ''
  type: Careers
  url: https://www.flint.com/careers
- group: commercial
  href: https://artifacts.apis.io/flint/terms/flint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flint/privacy/flint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flint/compliance/flint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flint-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/flint/data-license/flint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flint-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tryflint/agent-plugin
created: '2026-07-17'
description: Flint (Flint Technologies Inc., tryflint.com / flint.com) is an AI web platform for marketing teams that programmatically generates on-brand, high-converting landing pages and runs autonomous agents — including a Google Ad agent — to keep ad accounts optimized. Its products are Pages (AI-generated landing pages), Agents (autonomous campaign upkeep), and an Agent Tasks REST API plus a hosted MCP server that let developers create, modify, and publish pages from Claude, Clay, Relay.app, or any HTTP client. Backed by Accel. This profile was enriched from Flint's public developer documentation, MCP OAuth discovery metadata, and security surface.
finops:
- has_sources: true
  method: derived
  name: Flint Finops
  primary_unit: ''
  service_category: ''
  slug: flint-finops
  template: true
image: https://www.flint.com/images/favicon-144x144.png
layout: provider
mcp_servers:
- description: Flint's official hosted remote MCP server (HTTP). Add it as a custom connector in Claude (claude.ai/settings/connectors), with `claude mcp add flint --transport http https://mcp.tryflint.com/mcp` in C
  name: Flint MCP Server
  slug: flint
modified: '2026-08-13'
name: Flint
nav: Providers
network: true
overview: 'Flint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent Tasks API, and 1 more. Tagged areas include Company, Artificial Intelligence, Marketing, Landing Pages, and Agents.


  The Flint catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Flint''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, authentication, and 44 more developer resources.'
plans:
- name: Flint Plans Pricing
  plan_count: 3
  slug: flint-plans-pricing
- name: Flint Price Estimates
  plan_count: 0
  slug: flint-price-estimates
random_paper: 21
rate_limits:
- limit_count: 0
  name: Flint Rate Limits
  slug: flint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Flint API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: flint-rules
scopes:
- name: Flint Scopes
  scope_count: 7
  slug: flint-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.99
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 61.8
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 67.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flint/flint-2026-07-25T214758.png
security:
- kind: authentication
  name: Flint Authentication
  slug: flint-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Flint Domain Security
  slug: flint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flint Vulnerability Disclosure
  slug: flint-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flint Trust Center
  slug: flint-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: edit-site
  slug: flint-edit-site
  url: https://artifacts.apis.io/flint/skills/flint-edit-site.md
- name: Generate on-brand landing pages from a template
  slug: flint-generate-landing-pages
  url: https://artifacts.apis.io/flint/skills/flint-generate-landing-pages.md
- name: Modify a Flint site with a prompt agent
  slug: flint-prompt-edit-site
  url: https://artifacts.apis.io/flint/skills/flint-prompt-edit-site.md
slug: flint
tags:
- Company
- Artificial Intelligence
- Marketing
- Landing Pages
- Agents
- MCP
- Web
- Advertising
- Google Ads
- Website Builder
website: https://www.flint.com/
---
