---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Reprise MCP server is a remote Model Context Protocol endpoint that lets any MCP-compatible AI assistant — Claude, ChatGPT, Codex, Microsoft Copilot, Gemini, Cursor — drive the whole Reprise platf
  name: Reprise MCP Server
  slug: mcp
- description: The Clone Environment Data API returns viewer session analytics for published Reprise Clone Environment demos as a single JSON pipe (api_replicate_analytics). The response carries a meta block of colu
  name: Reprise Clone Environment Data API
  slug: data-api
- description: 'The HTML Environment Data API returns click-level viewer activity for published Reprise HTML Environment (Product Tour) demos through a single endpoint, replay_session_activity. Each record describes '
  name: Reprise HTML Environment Data API
  slug: html-environment-data-api
artifact_total: 19
common:
- group: company
  title: ''
  type: Website
  url: https://www.reprise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://reprise.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://reprise.zendesk.com/hc/en-us/articles/18940321925659-HTML-Environment-Data-API
- group: start
  title: ''
  type: GettingStarted
  url: https://reprise.zendesk.com/hc/en-us/articles/12519794531099-New-to-Reprise-Get-Started-Here
- group: operate
  title: ''
  type: Support
  url: https://reprise.zendesk.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetReprise
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getreprise
- group: other
  title: ''
  type: X
  url: https://x.com/getreprise
- group: company
  title: ''
  type: Blog
  url: https://www.reprise.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reprise.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.reprise.com/get-started-reprise
- group: start
  title: ''
  type: Login
  url: https://app.getreprise.com/auth/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reprise.com/tc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reprise.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reprise.com/
- group: auth
  href: https://artifacts.apis.io/reprise/security/reprise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reprise-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.reprise.com/platform/enterprise-scale-and-security
- group: auth
  href: https://artifacts.apis.io/reprise/security/reprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reprise-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/reprise/plans/reprise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reprise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reprise/rate-limits/reprise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reprise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reprise/finops/reprise-finops.yml
  title: ''
  type: FinOps
  url: finops/reprise-finops.yml
- group: agent
  href: https://artifacts.apis.io/reprise/mcp/reprise-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reprise-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reprise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reprise/llms/reprise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reprise-llms.txt
- group: agent
  href: https://artifacts.apis.io/reprise/well-known/reprise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reprise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/reprise/authentication/reprise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reprise-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reprise/scopes/reprise-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reprise-scopes.yml
- group: design
  href: https://artifacts.apis.io/reprise/conformance/reprise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reprise-conformance.yml
- group: design
  href: https://artifacts.apis.io/reprise/errors/reprise-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/reprise-error-codes.yml
- group: design
  href: https://artifacts.apis.io/reprise/lifecycle/reprise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reprise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reprise/conventions/reprise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reprise-conventions.yml
- group: design
  href: https://artifacts.apis.io/reprise/data-model/reprise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reprise-data-model.yml
- group: design
  href: https://artifacts.apis.io/reprise/components/reprise-components.yml
  title: ''
  type: Components
  url: components/reprise-components.yml
- group: build
  href: https://artifacts.apis.io/reprise/packages/reprise-packages.yml
  title: ''
  type: Packages
  url: packages/reprise-packages.yml
- group: other
  href: https://artifacts.apis.io/reprise/privacy/reprise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reprise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reprise/compliance/reprise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reprise-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getreprise/reprise-skills
created: 2026-06-13
description: Reprise is the enterprise demo creation platform sales, presales and marketing teams use to build no-code interactive product demos — guided Product Tours captured from a live front end, Data Injection that overlays prospect-specific data on a real application, and full Clone Environments that reproduce an application down to the code. Reprise ships a remote Model Context Protocol server at app.getreprise.com that exposes more than 100 atomic demo-authoring tools to any MCP client (Claude, ChatGPT, Copilot, Gemini, Codex) over OAuth 2.0 authorization code with PKCE, plus two token-authenticated analytics Data APIs (HTML Environment replay_session_activity and Clone Environment api_replicate_analytics) for pulling click-level demo engagement data into a warehouse. Reprise is SOC 2 Type 2 and ISO/IEC 27001:2022 certified, with SSO and RBAC in every package, and has served over 20 million demos for customers including Databricks, ServiceNow, Cloudera, 1Password, Commvault and iCIMS.
finops:
- has_sources: true
  method: derived
  name: Reprise Finops
  primary_unit: ''
  service_category: ''
  slug: reprise-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reprise.png
jsonld:
- class_count: 0
  name: Reprise Context
  property_count: 0
  slug: reprise-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.getreprise.com over HTTP requiring OAuth; 83 tools listed.
  name: Reprise MCP Server
  slug: reprise
modified: '2026-08-13'
name: Reprise
nav: Providers
network: true
overview: 'Reprise is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Demo Automation, Product Tours, Sales Demos, Interactive Demos, and Sandbox Environments.


  The Reprise catalog on APIs.io includes 1 JSON-LD context.


  Reprise''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Reprise Plans Pricing
  plan_count: 1
  slug: reprise-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Reprise Rate Limits
  slug: reprise-rate-limits
scopes:
- name: Reprise Scopes
  scope_count: 1
  slug: reprise-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 40.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.76
  coverage:
    artifact_dirs: 28
    catalog_earned: 61.0
    catalog_earned_first_party: 16.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 15.7
    developer_ergonomics: 41.9
    discoverability: 80.0
    operational_transparency: 38.1
  previous_composite: 43.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reprise/reprise-2026-06-20T192911.png
security:
- kind: authentication
  name: Reprise Authentication
  slug: reprise-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Reprise Domain Security
  slug: reprise-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Reprise Trust Center
  slug: reprise-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022
skill_count: 7
skills:
- name: reprise-clone-config
  slug: reprise-clone-config
  url: https://artifacts.apis.io/reprise/skills/reprise-clone-config.md
- name: reprise-injection
  slug: reprise-injection
  url: https://artifacts.apis.io/reprise/skills/reprise-injection.md
- name: reprise-mcp
  slug: reprise-mcp
  url: https://artifacts.apis.io/reprise/skills/reprise-mcp.md
- name: reprise-session-close
  slug: reprise-session-close
  url: https://artifacts.apis.io/reprise/skills/reprise-session-close.md
- name: reprise-tour-capture
  slug: reprise-tour-capture
  url: https://artifacts.apis.io/reprise/skills/reprise-tour-capture.md
- name: reprise-tour-edit
  slug: reprise-tour-edit
  url: https://artifacts.apis.io/reprise/skills/reprise-tour-edit.md
- name: reprise-tour-id-model
  slug: reprise-tour-id-model
  url: https://artifacts.apis.io/reprise/skills/reprise-tour-id-model.md
slug: reprise
tags:
- Demo Automation
- Product Tours
- Sales Demos
- Interactive Demos
- Sandbox Environments
- Enterprise Sales
- Marketing Technology
- Sales Enablement
- MCP
- Agent Tooling
- Demo Analytics
website: https://www.reprise.com/
---
