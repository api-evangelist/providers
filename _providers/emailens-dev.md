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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Complete reference for the Emailens REST API, preview emails, manage API keys, audit domains, and create share links.
  name: Emailens API
  slug: emailens-api
- baseURL: https://app.emailens.dev
  baseurl_source: declared
  description: 'emailens-dev API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: emailens-dev API
  slug: emailens-dev-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/emailens-dev/rate-limits/emailens-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emailens-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emailens-dev/plans/emailens-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailens-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emailens-dev/rules/emailens-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/emailens-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/emailens-dev/json-ld/emailens-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailens-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/emailens-dev/vocabulary/emailens-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailens-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emailens-dev/data-model/emailens-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailens-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/emailens-dev/cli/emailens-dev-cli.yml
  title: ''
  type: CLI
  url: cli/emailens-dev-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://emailens.dev/security
- group: auth
  href: https://artifacts.apis.io/emailens-dev/authentication/emailens-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailens-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/emailens-dev/errors/emailens-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emailens-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emailens-dev/conformance/emailens-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailens-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailens-dev/llms/emailens-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailens-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/emailens-dev/mcp/emailens-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emailens-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/emailens-dev/well-known/emailens-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emailens-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/emailens-dev/well-known/emailens-dev-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emailens-dev-app-security.txt
- group: agent
  href: https://artifacts.apis.io/emailens-dev/well-known/emailens-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emailens-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/emailens-dev/hosts/emailens-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emailens-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/emailens-dev/vendors/emailens-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emailens-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/emailens-dev/packages/emailens-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/emailens-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/emailens-dev/packages/emailens-dev-packages.yml
  title: ''
  type: Packages
  url: packages/emailens-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emailens.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://emailens.dev/security
- group: start
  title: ''
  type: Sandbox
  url: https://emailens.dev/sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://emailens.dev/email-css/media
- group: start
  title: ''
  type: Login
  url: https://app.emailens.dev/auth/login
- group: auth
  href: https://artifacts.apis.io/emailens-dev/security/emailens-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emailens-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/emailens-dev/security/emailens-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emailens-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emailens-dev/security/emailens-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailens-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emailens.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emailens.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.emailens.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://emailens.dev/guides
- group: company
  title: ''
  type: Blog
  url: https://emailens.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emailens
- group: commercial
  title: ''
  type: Pricing
  url: https://emailens.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emailens.dev/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/emailens/mcp
coverage:
  checked: '2026-10-30'
  detail: API documentation is public but requires API keys or session cookies to access the endpoints.
  evidence:
  - status: 200
    url: https://docs.emailens.dev/api
  reason: auth-required
  state: gated
created: '2026-10-30'
description: Emailens provides a SaaS platform that lets users preview how their HTML emails render across 21 major inboxes, including Gmail, Outlook, and dark mode variations, before sending. It offers a free forever tier and paid plans starting at $9/month, with tools for fixing broken CSS, testing email designs, and accessing an open‑source email CSS engine. The service includes comprehensive documentation, guides, a blog, and public APIs for integration, and its codebase is hosted on GitHub.
finops:
- has_sources: true
  method: derived
  name: emailens-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: emailens-dev-finops
  template: false
image: https://emailens.dev/opengraph-image
json_schemas:
- name: PostApiDeliverabilityResponse
  property_count: 7
  slug: emailens-dev-post-api-deliverability-response
- name: PostApiExtensionPrepareRequest
  property_count: 2
  slug: emailens-dev-post-api-extension-prepare-request
- name: PostApiMcpRequest
  property_count: 4
  slug: emailens-dev-post-api-mcp-request
- name: PostApiPreviewRequest
  property_count: 4
  slug: emailens-dev-post-api-preview-request
- name: PostApiPreviewResponse
  property_count: 9
  slug: emailens-dev-post-api-preview-response
- name: PostApiSandboxSmtpCredentialsResponse
  property_count: 1
  slug: emailens-dev-post-api-sandbox-smtp-credentials-response
jsonld:
- class_count: 14
  name: Emailens Dev Context
  property_count: 33
  slug: emailens-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at emailens.dev requiring an API key.
  name: emailens-dev MCP Server
  slug: emailens-dev-mcp-yml
modified: '2026-10-30'
name: emailens-dev
nav: Providers
network: true
overview: 'emailens-dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email, CSS, Rendering, Testing, and Software-as-a-Service.


  The emailens-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  emailens-dev''s developer surface includes CLI, authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: emailens-dev Plans Pricing
  plan_count: 3
  slug: emailens-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 6
  name: emailens-dev Rate Limits
  slug: emailens-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: emailens-dev API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: emailens-dev-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 54.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.81
  coverage:
    artifact_dirs: 33
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 71.4
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: emailens-dev Authentication
  slug: emailens-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: emailens-dev Domain Security
  slug: emailens-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: emailens-dev Vulnerability Disclosure
  slug: emailens-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: emailens-dev Trust Center
  slug: emailens-dev-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: emailens-dev
tags:
- Email
- CSS
- Rendering
- Testing
- Software-as-a-Service
website: https://emailens.dev/
---
