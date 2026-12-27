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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Tallyfy workflow automation. Organization-scoped resources (/organizations/{org_id}/checklists, /runs, /tasks, ...) with Bearer-token auth (personal, application, or OAuth 2.0 access toke
  name: Tallyfy REST API
  slug: tallyfy-rest-api
artifact_total: 10
asyncapis:
- description: ''
  name: Tallyfy Webhooks
  slug: tallyfy-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/tallyfy/plans/tallyfy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tallyfy-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://tallyfy.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://tallyfy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tallyfy.com/products/pro/integrations/open-api/
- group: docs
  title: ''
  type: Documentation
  url: https://tallyfy.com/products/
- group: docs
  title: ''
  type: APIReference
  url: https://go.tallyfy.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://tallyfy.com/products/pro/integrations/open-api/how-to-integrate-with-tallyfy-using-api/
- group: auth
  href: https://artifacts.apis.io/tallyfy/authentication/tallyfy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tallyfy-authentication.yml
- group: design
  href: https://artifacts.apis.io/tallyfy/conventions/tallyfy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tallyfy-conventions.yml
- group: design
  href: https://artifacts.apis.io/tallyfy/data-model/tallyfy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tallyfy-data-model.yml
- group: design
  href: https://artifacts.apis.io/tallyfy/errors/tallyfy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tallyfy-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/tallyfy/rate-limits/tallyfy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tallyfy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tallyfy/conformance/tallyfy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tallyfy-conformance.yml
- group: design
  href: https://artifacts.apis.io/tallyfy/asyncapi/tallyfy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tallyfy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tallyfy/mcp/tallyfy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tallyfy-mcp.yml
- group: build
  href: https://artifacts.apis.io/tallyfy/cli/tallyfy-cli.yml
  title: ''
  type: CLI
  url: cli/tallyfy-cli.yml
- group: build
  href: https://artifacts.apis.io/tallyfy/packages/tallyfy-packages.yml
  title: ''
  type: Packages
  url: packages/tallyfy-packages.yml
- group: build
  href: https://artifacts.apis.io/tallyfy/packages/tallyfy-packages.yml
  title: ''
  type: SDKs
  url: packages/tallyfy-packages.yml
- group: agent
  href: https://artifacts.apis.io/tallyfy/llms/tallyfy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tallyfy-llms.txt
- group: agent
  href: https://artifacts.apis.io/tallyfy/well-known/tallyfy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tallyfy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tallyfy/well-known/tallyfy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tallyfy-security.txt
- group: auth
  href: https://artifacts.apis.io/tallyfy/security/tallyfy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallyfy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tallyfy/security/tallyfy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tallyfy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tallyfy.com/.well-known/security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tallyfy
- group: company
  title: ''
  type: Blog
  url: https://tallyfy.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://tallyfy.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://go.tallyfy.com
- group: operate
  title: ''
  type: Support
  url: https://tallyfy.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tallyfy.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tallyfy.com/legal/privacy/
- group: commercial
  href: https://artifacts.apis.io/tallyfy/terms/tallyfy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tallyfy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tallyfy/privacy/tallyfy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tallyfy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tallyfy/eligibility/tallyfy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tallyfy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tallyfy/data-license/tallyfy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tallyfy-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tallyfy/repeatable
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tallyfy/claude-plugin
created: '2026-07-17'
description: Tallyfy is workflow and business process management software that lets teams document, launch, track, and automate repeatable processes, SOPs, approvals, and forms without code. Its REST API models templates as "checklists" and processes as "runs" and exposes tasks, form fields (captures), kick-off forms, guests, members, groups, tags, and folders. Developers and AI agents can embed Tallyfy through the REST API, outbound JSON webhooks, a public hosted MCP server (mcp.tallyfy.com), an official Go CLI, and an n8n community node.
finops:
- has_sources: true
  method: derived
  name: Tallyfy Finops
  primary_unit: seat
  service_category: ''
  slug: tallyfy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tallyfy.png
layout: provider
mcp_servers:
- description: 'Official public, hosted Tallyfy MCP server. Every tool calls the public Tallyfy REST API on behalf of the authenticated user, so an assistant only ever sees data the signed-in user is allowed to see. '
  name: Tallyfy MCP Server
  slug: tallyfy
modified: '2026-10-06'
name: Tallyfy
nav: Providers
network: true
overview: 'Tallyfy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workflow Automation, Business Process Management, SOPs, and Task.


  The Tallyfy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tallyfy''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Tallyfy Plans Pricing
  plan_count: 5
  slug: tallyfy-plans-pricing
- name: Tallyfy Price Estimates
  plan_count: 0
  slug: tallyfy-price-estimates
random_paper: 13
rate_limits:
- limit_count: 1
  name: Tallyfy Rate Limits
  slug: tallyfy-rate-limits
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 54.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 78.4
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 57.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tallyfy/tallyfy-2026-08-17T082246.png
security:
- kind: authentication
  name: Tallyfy Authentication
  slug: tallyfy-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Tallyfy Domain Security
  slug: tallyfy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tallyfy Vulnerability Disclosure
  slug: tallyfy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tallyfy
tags:
- Company
- Workflow Automation
- Business Process Management
- SOPs
- Task
- Approvals
- Forms
- Process Management
- No-Code
website: https://tallyfy.com
---
