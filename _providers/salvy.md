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
  - sandbox
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Salvy Agentic Access
  operation_count: 103
  slug: salvy-agentic-access
  summary_line: 103 operations · 56 acting
api_count: 3
apis:
- baseURL: https://api.salvy.com.br
  baseurl_source: declared
  description: The Outgoing Webhooks API from Salvy, for outgoing webhooks.
  name: Salvy Outgoing Webhooks API
  slug: salvy-outgoing-webhooks-api
- baseURL: https://api.salvy.com.br
  baseurl_source: declared
  description: The Public API API from Salvy, for public api.
  name: Salvy Public API
  slug: salvy-public-api-api
artifact_total: 17
asyncapis:
- description: ''
  name: Salvy Webhooks
  slug: salvy-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/salvy/agentic-access/salvy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salvy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/salvy/rate-limits/salvy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salvy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salvy/plans/salvy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salvy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salvy/rules/salvy-rules.yml
  title: ''
  type: Spectral
  url: rules/salvy-rules.yml
- group: design
  href: https://artifacts.apis.io/salvy/vocabulary/salvy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salvy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salvy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salvy/asyncapi/salvy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/salvy-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/salvy/changelog/salvy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salvy-changelog.yml
- group: design
  href: https://artifacts.apis.io/salvy/conventions/salvy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/salvy-conventions.yml
- group: design
  href: https://artifacts.apis.io/salvy/conventions/salvy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salvy-conventions.yml
- group: start
  href: https://artifacts.apis.io/salvy/sandbox/salvy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/salvy-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/salvy/authentication/salvy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salvy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salvy/scopes/salvy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salvy-scopes.yml
- group: operate
  href: https://artifacts.apis.io/salvy/lifecycle/salvy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/salvy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salvy/lifecycle/salvy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salvy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salvy/errors/salvy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/salvy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/salvy/errors/salvy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salvy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salvy/conformance/salvy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salvy-conformance.yml
- group: other
  href: https://artifacts.apis.io/salvy/overlays/salvy-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salvy-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salvy/llms/salvy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salvy-llms.txt
- group: other
  href: https://artifacts.apis.io/salvy/a2a/salvy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/salvy-a2a.yml
- group: build
  href: https://artifacts.apis.io/salvy/mcp/salvy-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/salvy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/salvy/mcp/salvy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salvy-mcp.yml
- group: auth
  href: https://artifacts.apis.io/salvy/well-known/salvy-ajuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/salvy-ajuda-security.txt
- group: agent
  href: https://artifacts.apis.io/salvy/well-known/salvy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salvy-well-known.yml
- group: other
  href: https://artifacts.apis.io/salvy/hosts/salvy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salvy-hosts.yml
- group: build
  href: https://artifacts.apis.io/salvy/integrations/salvy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/salvy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/salvy/vendors/salvy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salvy-vendors.yml
- group: build
  href: https://artifacts.apis.io/salvy/packages/salvy-packages.yml
  title: ''
  type: SDKs
  url: packages/salvy-packages.yml
- group: build
  href: https://artifacts.apis.io/salvy/packages/salvy-packages.yml
  title: ''
  type: Packages
  url: packages/salvy-packages.yml
- group: auth
  href: https://artifacts.apis.io/salvy/security/salvy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salvy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salvy.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salvy.com.br/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.salvy.com.br/api-reference/v3/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salvy.com.br/api-reference/v3/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://salvy.com.br/planos
- group: start
  title: ''
  type: SignUp
  url: https://app.salvy.com.br/sign-up
- group: operate
  title: ''
  type: HelpCenter
  url: https://ajuda.salvy.com.br/pt-BR/
- group: company
  title: ''
  type: Blog
  url: https://blog.salvy.com.br/
- group: operate
  title: ''
  type: ChangeLog
  url: https://salvy.com.br/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salvy.com.br/termos-e-condicoes-linhas-corporativas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salvy.com.br/politica-de-privacidade
- group: operate
  title: ''
  type: Contact
  url: https://salvy.com.br/contato
- group: company
  title: ''
  type: LinkedIn
  url: https://br.linkedin.com/company/use-salvy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.salvy.com.br/llms.txt
created: '2026-12-23'
description: Salvy is a Brazilian business mobile carrier (salvy.com.br) offering no-lock-in corporate cell plans with physical SIM, eSIM, global eSIM and virtual numbers, managed from a web dashboard that shows usage per line, cost center and team. Its public REST API (v3, documented at docs.salvy.com.br) lets companies manage phone lines, area codes, employees, equipment, invoices and NF-e, receive SMS and webhooks, and run batch tasks, with separate sandbox and production environments. Backed by Y Combinator.
image: https://framerusercontent.com/assets/AMtGJ409FWYOojEAYYjzio8Cyos.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.salvy.com.br over streamable HTTP requiring OAuth; 59 tools listed.
  name: Salvy MCP
  slug: salvy-mcp
modified: '2026-12-23'
name: Salvy
nav: Providers
network: true
overview: 'Salvy publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Outgoing Webhooks API and Public API. Tagged areas include Company, Telecommunications, Mobile, eSIM, and Virtual Numbers.


  The Salvy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Salvy''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Salvy Plans Pricing
  plan_count: 6
  slug: salvy-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Salvy Rate Limits
  slug: salvy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Salvy API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: salvy-rules
scopes:
- name: Salvy Scopes
  scope_count: 47
  slug: salvy-scopes
  summary_line: 47 scopes
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 20.4
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 62.4
    developer_ergonomics: 62.2
    discoverability: 90.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Salvy Authentication
  slug: salvy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Salvy Domain Security
  slug: salvy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: salvy-admission-create-line
  slug: salvy-admission-create-line
  url: https://artifacts.apis.io/salvy/skills/salvy-admission-create-line.md
- name: salvy-asset-sale-statement
  slug: salvy-asset-sale-statement
  url: https://artifacts.apis.io/salvy/skills/salvy-asset-sale-statement.md
- name: salvy-cost-center-allocation
  slug: salvy-cost-center-allocation
  url: https://artifacts.apis.io/salvy/skills/salvy-cost-center-allocation.md
- name: salvy-data-usage-ranking
  slug: salvy-data-usage-ranking
  url: https://artifacts.apis.io/salvy/skills/salvy-data-usage-ranking.md
- name: salvy-invoice-nfe-accounts-payable
  slug: salvy-invoice-nfe-accounts-payable
  url: https://artifacts.apis.io/salvy/skills/salvy-invoice-nfe-accounts-payable.md
- name: salvy-offboarding-block-lines
  slug: salvy-offboarding-block-lines
  url: https://artifacts.apis.io/salvy/skills/salvy-offboarding-block-lines.md
slug: salvy
tags:
- Company
- Telecommunications
- Mobile
- eSIM
- Virtual Numbers
- SMS
- Webhook
- Brazil
website: https://salvy.com.br/
---
