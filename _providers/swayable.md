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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only REST API returning the published results of the creative tests Swayable has shared with an organization: test listings, per-metric lift by ad and published segment, metric and segment catalo'
  name: Swayable Results API
  slug: results-api
- description: Remote Model Context Protocol server (stateless Streamable HTTP, server name swayable-results) exposing the same read-only Results data as tools for AI assistants. Claude, ChatGPT and Gemini Enterpris
  name: Swayable Results MCP Server
  slug: results-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/swayable/rate-limits/swayable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swayable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swayable/plans/swayable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swayable-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swayable/conventions/swayable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swayable-conventions.yml
- group: auth
  href: https://artifacts.apis.io/swayable/authentication/swayable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swayable-authentication.yml
- group: design
  href: https://artifacts.apis.io/swayable/lifecycle/swayable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swayable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swayable/errors/swayable-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/swayable-error-codes.yml
- group: design
  href: https://artifacts.apis.io/swayable/conformance/swayable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swayable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swayable/mcp/swayable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swayable-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swayable/well-known/swayable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swayable-well-known.yml
- group: other
  href: https://artifacts.apis.io/swayable/hosts/swayable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swayable-hosts.yml
- group: build
  href: https://artifacts.apis.io/swayable/integrations/swayable-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swayable-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/swayable/vendors/swayable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swayable-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.swayable.com/
- group: auth
  href: https://artifacts.apis.io/swayable/security/swayable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swayable-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.swayable.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.swayable.com/docs/tools-and-rest-api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.swayable.com/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://www.swayable.com/docs/troubleshooting-and-faq/
- group: company
  title: ''
  type: Blog
  url: https://www.swayable.com/insights/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.swayable.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.swayable.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.swayable.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.swayable.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swayable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swayable/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.swayable.com/privacy-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.swayable.com/mcp
  - status: 403
    url: https://get.swayable.com/mcp
  - status: 403
    url: https://insights.swayable.com/mcp
  - status: 200
    url: http://swayable.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Swayable is a creative testing and ad effectiveness platform, incorporated as a public benefit corporation, that measures how media content changes opinions using randomized controlled trials. Brands, agencies, foundations and campaigns use it to pre-test creative. Its read-only Results API (REST at results.swayable.com/v1) and a remote MCP server (results.swayable.com/mcp) expose an organization's published study results, segment slices and tracker series to data warehouses, BI tools and AI assistants.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at results.swayable.com requiring OAuth; 9 tools listed.
  name: Swayable Results MCP server
  slug: swayable-results
modified: '2026-12-24'
name: Swayable
nav: Providers
network: true
overview: 'Swayable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creative Testing, Advertising, Market Research, and Analytics.


  Swayable''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Swayable Plans Pricing
  plan_count: 3
  slug: swayable-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Swayable Rate Limits
  slug: swayable-rate-limits
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 33.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Swayable Authentication
  slug: swayable-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Swayable Domain Security
  slug: swayable-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swayable
tags:
- Company
- Creative Testing
- Advertising
- Market Research
- Analytics
- MCP
- Brand Measurement
website: https://www.swayable.com/
---
