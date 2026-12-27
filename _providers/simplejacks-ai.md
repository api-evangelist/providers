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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Simple Jacks Agentic Access
  operation_count: 10
  slug: simplejacks-ai-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Public streamable-HTTP MCP guide hub (simplejacks-hub) that searches published guides and sources, returns guide workbooks and worked examples, runs illustrative guide arithmetic, and routes to domain
  name: Simple Jacks Guide Hub MCP Server
  slug: guide-hub-mcp
- description: 'Public MCP connector for California sales and use tax on software and SaaS from January 1, 2027: review a buyer software quote or agreement, audit vendor invoices, and generate an educational buyer or'
  name: Simple Jacks California Software Tax (SB 122) MCP Server
  slug: ca-software-tax-mcp
- description: 'Public Simple Jacks product, plan and app directory over streamable-HTTP MCP: find apps, latest posts and releases, plans, an app record graph, and look a term up across app graphs.'
  name: Simple Jacks Site Directory MCP Server
  slug: site-directory-mcp
- baseURL: https://simplejacks.ai/api/v1
  baseurl_source: declared
  description: Guide metadata and operation choices.
  name: Simple Jacks Guides API
  slug: simplejacks-ai-guides-api
- baseURL: https://simplejacks.ai/api/v1
  baseurl_source: declared
  description: Configured generic tool routes.
  name: Simple Jacks Routing API
  slug: simplejacks-ai-routing-api
- baseURL: https://simplejacks.ai/api/v1
  baseurl_source: declared
  description: Indexed publisher text.
  name: Simple Jacks Search API
  slug: simplejacks-ai-search-api
- baseURL: https://simplejacks.ai/api/v1
  baseurl_source: declared
  description: Complete indexed items with citations.
  name: Simple Jacks Sources API
  slug: simplejacks-ai-sources-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/simplejacks-ai/agentic-access/simplejacks-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplejacks-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/simplejacks-ai/rate-limits/simplejacks-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplejacks-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplejacks-ai/plans/simplejacks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplejacks-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/rules/simplejacks-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/simplejacks-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/json-ld/simplejacks-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplejacks-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/vocabulary/simplejacks-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplejacks-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplejacks-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/data-model/simplejacks-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplejacks-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/simplejacks-ai/cli/simplejacks-ai-cli.yml
  title: ''
  type: CLI
  url: cli/simplejacks-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/simplejacks-ai/changelog/simplejacks-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simplejacks-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/conventions/simplejacks-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplejacks-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simplejacks-ai/authentication/simplejacks-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplejacks-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplejacks-ai/scopes/simplejacks-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simplejacks-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/lifecycle/simplejacks-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplejacks-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/errors/simplejacks-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplejacks-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplejacks-ai/conformance/simplejacks-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplejacks-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simplejacks-ai/llms/simplejacks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplejacks-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/simplejacks-ai/mcp/simplejacks-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/simplejacks-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simplejacks-ai/mcp/simplejacks-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplejacks-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simplejacks-ai/well-known/simplejacks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplejacks-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplejacks-ai/hosts/simplejacks-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplejacks-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplejacks-ai/integrations/simplejacks-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simplejacks-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simplejacks-ai/vendors/simplejacks-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplejacks-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/simplejacks-ai/packages/simplejacks-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/simplejacks-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/simplejacks-ai/packages/simplejacks-ai-packages.yml
  title: ''
  type: Packages
  url: packages/simplejacks-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://simplejacks.ai/status/
- group: auth
  title: ''
  type: Security
  url: https://simplejacks.ai/security/
- group: company
  title: ''
  type: Website
  url: https://simplejacks.ai/
- group: auth
  href: https://artifacts.apis.io/simplejacks-ai/security/simplejacks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplejacks-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simplejacks.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://simplejacks.ai/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://simplejacks.ai/developers/
- group: operate
  title: ''
  type: Support
  url: https://simplejacks.ai/help/
- group: company
  title: ''
  type: Blog
  url: https://simplejacks.ai/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://simplejacks.ai/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://simplejacks.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.simplejacks.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplejacks.ai/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplejacks.ai/legal/#privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplejacks-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://simplejacks.ai/changes/
- group: other
  title: ''
  type: APICatalog
  url: https://simplejacks.ai/.well-known/api-catalog
- group: other
  title: ''
  type: Subprocessors
  url: https://simplejacks.ai/legal/who-handles-your-data/
created: '2026-12-24'
description: 'Simple Jacks makes tax and accounting software for people who prepare returns and keep books: TaxChat, Tax Desk, Advisor, Jackbot and the Law Library in the browser, and Workbook Studio, Ledger and Integration Studio as Mac previews. For developers and agents it publishes a read-only, unauthenticated guide discovery REST API described by OpenAPI 3.1, a public MCP guide hub (plus a strict read-only directory hub), the California Software Tax (SB 122) MCP connector for reviewing software quotes and invoices under California''s sales and use tax on software from January 1, 2027, a site-directory MCP server, published Agent Skills, and a pinned command-line client (sj).'
image: https://simplejacks.ai/share.png
json_schemas:
- name: FetchItem
  property_count: 21
  slug: simplejacks-ai-fetch-item
- name: GuideList
  property_count: 3
  slug: simplejacks-ai-guide-list
- name: Guide
  property_count: 22
  slug: simplejacks-ai-guide
- name: SearchResult
  property_count: 4
  slug: simplejacks-ai-search-result
- name: ToolRouteList
  property_count: 3
  slug: simplejacks-ai-tool-route-list
jsonld:
- class_count: 13
  name: Simplejacks Ai Context
  property_count: 52
  slug: simplejacks-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at simplejacks.ai over streamable HTTP; 17 tools listed.
  name: Simple Jacks MCP Server
  slug: simplejacks-hub
- description: ''
  name: MCP server card (SEP-1649)
  slug: mcp-server-card-sep-1649
- description: ''
  name: MCP registry descriptor
  slug: mcp-registry-descriptor
- description: ''
  name: Read-only directory registry descriptor
  slug: read-only-directory-registry-descriptor
- description: ''
  name: MCP registry descriptor
  slug: mcp-registry-descriptor-2
- description: ''
  name: MCP registry descriptor
  slug: mcp-registry-descriptor-3
modified: '2026-12-24'
name: Simple Jacks
nav: Providers
network: true
overview: 'Simple Jacks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Guides API, Routing API, Search API, and 4 more. Tagged areas include Company, Tax, Accounting, Sales Tax, and California.


  The Simple Jacks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Simple Jacks'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: Simple Jacks Plans Pricing
  plan_count: 4
  slug: simplejacks-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Simple Jacks Rate Limits
  slug: simplejacks-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Simple Jacks API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 2
  slug: simplejacks-ai-rules
scopes:
- name: Simple Jacks Scopes
  scope_count: 3
  slug: simplejacks-ai-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 64.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 72.1
    discoverability: 86.7
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Simple Jacks Authentication
  slug: simplejacks-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Simple Jacks Domain Security
  slug: simplejacks-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Simple Jacks Vulnerability Disclosure
  slug: simplejacks-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Simple Jacks Trust Center
  slug: simplejacks-ai-trust-center
  summary_line: trust center published
skill_count: 14
skills:
- name: simplejacks-bank-reconciliation
  slug: simplejacks-ai-bank-reconciliation
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-bank-reconciliation.md
- name: simplejacks-ca-software-tax
  slug: simplejacks-ai-ca-software-tax
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-ca-software-tax.md
- name: simplejacks-casualty-losses
  slug: simplejacks-ai-casualty-losses
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-casualty-losses.md
- name: simplejacks-discover-guides-rest
  slug: simplejacks-ai-discover-guides-rest
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-discover-guides-rest.md
- name: simplejacks-enrolled-agent-exam
  slug: simplejacks-ai-enrolled-agent-exam
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-enrolled-agent-exam.md
- name: simplejacks-find-guide
  slug: simplejacks-ai-find-guide
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-find-guide.md
- name: simplejacks-payroll-cash-forecast
  slug: simplejacks-ai-payroll-cash-forecast
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-payroll-cash-forecast.md
- name: simplejacks-profit-and-loss
  slug: simplejacks-ai-profit-and-loss
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-profit-and-loss.md
- name: sb122-ap-stack-triage
  slug: simplejacks-ai-sb122-ap-stack-triage
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-sb122-ap-stack-triage.md
- name: sb122-buyer-quote-review
  slug: simplejacks-ai-sb122-buyer-quote-review
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-sb122-buyer-quote-review.md
- name: sb122-invoice-audit
  slug: simplejacks-ai-sb122-invoice-audit
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-sb122-invoice-audit.md
- name: sb122-seller-readiness
  slug: simplejacks-ai-sb122-seller-readiness
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-sb122-seller-readiness.md
- name: simplejacks-section-1031-exchanges
  slug: simplejacks-ai-section-1031-exchanges
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-section-1031-exchanges.md
- name: simplejacks-stripe-payouts
  slug: simplejacks-ai-stripe-payouts
  url: https://artifacts.apis.io/simplejacks-ai/skills/simplejacks-ai-stripe-payouts.md
slug: simplejacks-ai
tags:
- Company
- Tax
- Accounting
- Sales Tax
- California
- Software Tax
- MCP
- Agent Skills
- Guides
- Bookkeeping
website: https://simplejacks.ai/
---
