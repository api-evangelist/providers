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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Workspace-scoped REST API to list templates, create presentations from templates, generate presentations from a prompt (asynchronous, poll-to-complete), upload reference files to ground generation, fe
  name: Chronicle API
  slug: chronicle-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/chronicle/plans/chronicle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chronicle-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/chronicle/security/chronicle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chronicle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chronicle/security/chronicle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chronicle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chroniclehq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chroniclehq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chroniclehq.com/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chroniclehq.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chroniclehq.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://chroniclehq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.chroniclehq.com/start
- group: start
  title: ''
  type: Login
  url: https://app.chroniclehq.com
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/chroniclehqfaq/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.chroniclehq.com/get-help
- group: company
  title: ''
  type: Blog
  url: https://chroniclehq.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chroniclehq.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chroniclehq.com/privacy-policy-2
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chroniclehq
- group: auth
  title: ''
  type: Compliance
  url: https://security.chroniclehq.com/
- group: build
  title: ''
  type: Integrations
  url: https://chroniclehq.com/integrations
- group: agent
  href: https://artifacts.apis.io/chronicle/mcp/chronicle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chronicle-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chronicle/llms/chronicle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chronicle-llms.txt
- group: agent
  href: https://artifacts.apis.io/chronicle/well-known/chronicle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chronicle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/chronicle/well-known/chronicle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chronicle-security.txt
- group: auth
  href: https://artifacts.apis.io/chronicle/authentication/chronicle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chronicle-authentication.yml
- group: design
  href: https://artifacts.apis.io/chronicle/errors/chronicle-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chronicle-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/chronicle/rate-limits/chronicle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chronicle-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chronicle/conventions/chronicle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chronicle-conventions.yml
- group: design
  href: https://artifacts.apis.io/chronicle/lifecycle/chronicle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chronicle-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/chronicle/changelog/chronicle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chronicle-changelog.yml
- group: design
  href: https://artifacts.apis.io/chronicle/conformance/chronicle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chronicle-conformance.yml
- group: design
  href: https://artifacts.apis.io/chronicle/data-model/chronicle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chronicle-data-model.yml
- group: auth
  href: https://artifacts.apis.io/chronicle/security/chronicle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chronicle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chronicle/well-known/chronicle-security.txt
  title: ''
  type: Security
  url: well-known/chronicle-security.txt
- group: agent
  href: https://artifacts.apis.io/chronicle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/chronicle/terms/chronicle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chronicle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chronicle/privacy/chronicle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chronicle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chronicle/compliance/chronicle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chronicle-compliance.yml
- group: other
  href: https://artifacts.apis.io/chronicle/eligibility/chronicle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chronicle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chronicle/ai-preferences/chronicle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chronicle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chronicle/data-license/chronicle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chronicle-data-license.yml
created: '2026-07-17'
description: 'Chronicle is an AI presentation platform (chroniclehq.com) that turns documents, notes, data, and business context into beautiful, fully editable, on-brand presentations, using templates from designers at Apple, McKinsey, BCG, and IDEO. Beyond the web app, Chronicle ships a developer surface: a workspace-scoped REST API at api.chroniclehq.com/api/v1 for listing templates, creating and generating presentations, uploading reference files, and polling asynchronous generation jobs; and a hosted, OAuth-secured MCP server at mcp.chroniclehq.com that lets AI agents (Claude, ChatGPT, Gemini) create presentations directly. Chronicle is used by teams including OpenAI, Ramp, Vercel, Notion, Figma, and Meta, and is backed by Accel.'
finops:
- has_sources: true
  method: derived
  name: Chronicle Finops
  primary_unit: user / month (annual)
  service_category: ''
  slug: chronicle-finops
  template: false
image: https://cms.chroniclehq.com/wp-content/uploads/2026/02/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chroniclehq.com over HTTP; 8 tools listed.
  name: Chronicle MCP Server
  slug: chronicle
modified: '2026-07-18'
name: Chronicle
nav: Providers
network: true
overview: 'Chronicle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Presentations, Artificial Intelligence, and Productivity.


  Chronicle''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, engineering blog, and 33 more developer resources.'
plans:
- name: Chronicle Plans Pricing
  plan_count: 5
  slug: chronicle-plans-pricing
- name: Chronicle Price Estimates
  plan_count: 0
  slug: chronicle-price-estimates
random_paper: 31
rate_limits:
- limit_count: 1
  name: Chronicle Rate Limits
  slug: chronicle-rate-limits
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 45.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.29
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 48.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chronicle/chronicle-2026-07-25T205309.png
security:
- kind: authentication
  name: Chronicle Authentication
  slug: chronicle-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Chronicle Domain Security
  slug: chronicle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Chronicle Vulnerability Disclosure
  slug: chronicle-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Chronicle Trust Center
  slug: chronicle-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Create a Chronicle presentation from a template
  slug: chronicle-create-from-template
  url: https://artifacts.apis.io/chronicle/skills/chronicle-create-from-template.md
- name: Generate a Chronicle presentation from a prompt
  slug: chronicle-generate-presentation
  url: https://artifacts.apis.io/chronicle/skills/chronicle-generate-presentation.md
slug: chronicle
tags:
- Company
- Cloud Saas
- Presentations
- Artificial Intelligence
- Productivity
- Content Generation
- Agents
- MCP
- Developer API
website: https://chroniclehq.com/
---
