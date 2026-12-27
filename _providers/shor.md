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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Shor Agentic Access
  operation_count: 76
  slug: shor-agentic-access
  summary_line: 76 operations · 33 acting
api_count: 3
apis:
- description: Hosted remote MCP server that connects AI assistants (Claude, ChatGPT, Cursor, Grok) to a Shor employer workspace over OAuth; each tool maps to a public API route and is filtered by the connection gra
  name: Shor MCP Server
  slug: shor-mcp-server
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Attachments API from Shor, for attachments.
  name: Shor Attachments API
  slug: shor-attachments-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Attention Items API from Shor, for attention items.
  name: Shor Attention Items API
  slug: shor-attention-items-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Balances API from Shor, for balances.
  name: Shor Balances API
  slug: shor-balances-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Business API from Shor, for business.
  name: Shor Business API
  slug: shor-business-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Contracts API from Shor, for contracts.
  name: Shor Contracts API
  slug: shor-contracts-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Countries API from Shor, for countries.
  name: Shor Countries API
  slug: shor-countries-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Country API from Shor, for country.
  name: Shor Country API
  slug: shor-country-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Coverage API from Shor, for coverage.
  name: Shor Coverage API
  slug: shor-coverage-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Entities API from Shor, for entities.
  name: Shor Entities API
  slug: shor-entities-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Estimates API from Shor, for estimates.
  name: Shor Estimates API
  slug: shor-estimates-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Exchange Rate API from Shor, for exchange rate.
  name: Shor Exchange Rate API
  slug: shor-exchange-rate-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Milestones API from Shor, for milestones.
  name: Shor Milestones API
  slug: shor-milestones-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Payment Requests API from Shor, for payment requests.
  name: Shor Payment Requests API
  slug: shor-payment-requests-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Payments API from Shor, for payments.
  name: Shor Payments API
  slug: shor-payments-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Search API from Shor, for search.
  name: Shor Search API
  slug: shor-search-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Talent API from Shor, for talent.
  name: Shor Talent API
  slug: shor-talent-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Tax Forms API from Shor, for tax forms.
  name: Shor Tax Forms API
  slug: shor-tax-forms-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Timesheets API from Shor, for timesheets.
  name: Shor Timesheets API
  slug: shor-timesheets-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Transactions API from Shor, for transactions.
  name: Shor Transactions API
  slug: shor-transactions-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Upcoming Payments API from Shor, for upcoming payments.
  name: Shor Upcoming Payments API
  slug: shor-upcoming-payments-api
- baseURL: https://api.shorpay.com/v1
  baseurl_source: declared
  description: The Workers API from Shor, for workers.
  name: Shor Workers API
  slug: shor-workers-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/shor/agentic-access/shor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shor-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shor/rate-limits/shor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shor-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.shorpay.com/developers/public-api
- group: commercial
  href: https://artifacts.apis.io/shor/plans/shor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shor-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shor/rules/shor-rules.yml
  title: ''
  type: Spectral
  url: rules/shor-rules.yml
- group: agent
  href: https://artifacts.apis.io/shor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shor/conventions/shor-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shor-conventions.yml
- group: design
  href: https://artifacts.apis.io/shor/conventions/shor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shor-conventions.yml
- group: start
  href: https://artifacts.apis.io/shor/sandbox/shor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shor-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.shorpay.com/platform/security
- group: auth
  href: https://artifacts.apis.io/shor/security/shor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shor/scopes/shor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shor-scopes.yml
- group: design
  href: https://artifacts.apis.io/shor/lifecycle/shor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shor/errors/shor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shor/conformance/shor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shor/llms/shor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shor-llms.txt
- group: other
  href: https://artifacts.apis.io/shor/a2a/shor-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shor-a2a.yml
- group: build
  href: https://artifacts.apis.io/shor/mcp/shor-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shor-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shor/mcp/shor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shor/well-known/shor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shor-well-known.yml
- group: other
  href: https://artifacts.apis.io/shor/hosts/shor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shor-hosts.yml
- group: build
  href: https://artifacts.apis.io/shor/integrations/shor-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shor/vendors/shor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shor/authentication/shor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shor-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://shorpay.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shorpay.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shorpay.com/api-reference/get-dated-provider-coverage-and-pricing-availability;-not-shor-hiring-readiness
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shorpay.com/quickstart/employer
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.shorpay.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://shorpay.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://auth.shorpay.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.shorpay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.shorpay.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.shorpay.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@shorpay.com
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/shor_pay
- group: auth
  href: https://artifacts.apis.io/shor/security/shor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shor-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.shorpay.com/platform/data-privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.shorpay.com/platform/data-privacy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.shorpay.com/platform/data-privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://app.shorpay.com/privacy-policy
created: '2026-12-23'
description: 'Shor is a Y Combinator-backed international payroll and employer-of-record platform for startups, letting companies hire, pay and manage contractors and full-time employees worldwide from one workspace. Its versioned public API (with a hosted, OAuth-protected MCP server for AI assistants) exposes the employer workspace: contracts and drafts, timesheets, milestones, payments and payment requests, balances, transactions, invoices, workers, amendments, offboarding, coverage and salary estimates.'
image: https://shorpay.com/opengraph-image.jpg?7b03f9371d351bfc
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shorpay.com over streamable HTTP requiring OAuth; 76 tools listed.
  name: Shor MCP
  slug: shor-mcp
modified: '2026-12-23'
name: Shor
nav: Providers
network: true
overview: 'Shor publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Attachments API, Attention Items API, Balances API, and 19 more. Tagged areas include Company, Payroll, Employer of Record, Contractors, and Global Hiring.


  The Shor catalog on APIs.io includes 1 Spectral governance ruleset.


  Shor''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 34 more developer resources.'
plans:
- name: Shor Plans Pricing
  plan_count: 7
  slug: shor-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Shor Rate Limits
  slug: shor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Shor API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: shor-rules
scopes:
- name: Shor Scopes
  scope_count: 12
  slug: shor-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 18.8
      score: 55.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.98
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shor Authentication
  slug: shor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shor Domain Security
  slug: shor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shor Vulnerability Disclosure
  slug: shor-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: shor-approve-timesheets
  slug: shor-approve-timesheets
  url: https://artifacts.apis.io/shor/skills/shor-approve-timesheets.md
- name: shor-manage-payments
  slug: shor-manage-payments
  url: https://artifacts.apis.io/shor/skills/shor-manage-payments.md
- name: shor-send-contractor-agreement
  slug: shor-send-contractor-agreement
  url: https://artifacts.apis.io/shor/skills/shor-send-contractor-agreement.md
slug: shor
tags:
- Company
- Payroll
- Employer of Record
- Contractors
- Global Hiring
- Payments
- Human Resources
- MCP
website: https://shorpay.com
---
