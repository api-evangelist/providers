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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Real Data Tech Stack API Agentic Access
  operation_count: 24
  slug: realdatahq-com-agentic-access
  summary_line: 24 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://realdatahq.com
  baseurl_source: declared
  description: Look up the technologies, DNS-verified SaaS accounts, email provider, SPF and DMARC of a domain; track stack changes, watch domains with webhooks and run bulk jobs.
  name: Real Data Tech Stack API
  slug: tech-stack-api
artifact_total: 16
asyncapis:
- description: ''
  name: Realdatahq Com Webhooks
  slug: realdatahq-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/realdatahq-com/agentic-access/realdatahq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realdatahq-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/realdatahq-com/rate-limits/realdatahq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/realdatahq-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/realdatahq-com/plans/realdatahq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realdatahq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/rules/realdatahq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/realdatahq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/json-ld/realdatahq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realdatahq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/realdatahq-com/vocabulary/realdatahq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realdatahq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/asyncapi/realdatahq-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/realdatahq-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/data-model/realdatahq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realdatahq-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/realdatahq-com/cli/realdatahq-com-cli.yml
  title: ''
  type: CLI
  url: cli/realdatahq-com-cli.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/conventions/realdatahq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/realdatahq-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/errors/realdatahq-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/realdatahq-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/errors/realdatahq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realdatahq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realdatahq-com/conformance/realdatahq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realdatahq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realdatahq-com/llms/realdatahq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realdatahq-com-llms.txt
- group: build
  href: https://artifacts.apis.io/realdatahq-com/mcp/realdatahq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/realdatahq-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/realdatahq-com/mcp/realdatahq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/realdatahq-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/realdatahq-com/hosts/realdatahq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realdatahq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/realdatahq-com/vendors/realdatahq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realdatahq-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/realdatahq-com/packages/realdatahq-com-packages.yml
  title: ''
  type: SDKs
  url: packages/realdatahq-com-packages.yml
- group: build
  href: https://artifacts.apis.io/realdatahq-com/packages/realdatahq-com-packages.yml
  title: ''
  type: Packages
  url: packages/realdatahq-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://realdatahq.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realdatahq.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://realdatahq.com/companies-using/news
- group: auth
  href: https://artifacts.apis.io/realdatahq-com/authentication/realdatahq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realdatahq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/realdatahq-com/security/realdatahq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realdatahq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realdatahq.com
- group: docs
  title: ''
  type: Documentation
  url: https://realdatahq.com/docs/tech-stack-api
- group: commercial
  title: ''
  type: Pricing
  url: https://realdatahq.com/tech-stack-api#packs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realdatahq.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realdatahq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realdatahq.com/privacy
created: '2026-12-17'
description: Real Data (realdatahq.com) sells clean public web data. Its Tech Stack API takes a domain and returns the technologies the site uses, with categories, evidence and first and last seen dates, plus the SaaS accounts its DNS verifies, its email provider, SPF and DMARC as JSON. The same API key works on a REST endpoint and a remote MCP server, and keys come with prepaid lookup packs. It also offers stack-change tracking, watch lists with signed webhooks, bulk jobs and BuiltWith/Wappalyzer-compatible endpoints.
image: https://realdatahq.com/og.png
json_schemas:
- name: BulkJob
  property_count: 15
  slug: realdatahq-com-bulk-job
- name: ChangeRow
  property_count: 18
  slug: realdatahq-com-change-row
- name: Coverage
  property_count: 6
  slug: realdatahq-com-coverage
- name: LookupResult
  property_count: 13
  slug: realdatahq-com-lookup-result
- name: ShopifyEvent
  property_count: 11
  slug: realdatahq-com-shopify-event
- name: StackChangeEvent
  property_count: 8
  slug: realdatahq-com-stack-change-event
jsonld:
- class_count: 15
  name: Realdatahq Com Context
  property_count: 78
  slug: realdatahq-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at realdatahq.com requiring an API key; 5 tools listed.
  name: Real Data Tech Stack MCP server
  slug: real-data-tech-stack-mcp-server
modified: '2026-12-17'
name: Real Data Tech Stack API
nav: Providers
network: true
overview: 'Real Data Tech Stack API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Real Data Tech Stack API. Tagged areas include Company, Techstack, Technographics, Web Data, and Domains.


  The Real Data Tech Stack API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Real Data Tech Stack API''s developer surface includes CLI, support, authentication, documentation, pricing, and 26 more developer resources.'
plans:
- name: Real Data Tech Stack API Plans Pricing
  plan_count: 3
  slug: realdatahq-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Real Data Tech Stack API Rate Limits
  slug: realdatahq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Real Data Tech Stack API API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 6
    warn: 3
  slug: realdatahq-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Real Data Tech Stack API Authentication
  slug: realdatahq-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Real Data Tech Stack API Domain Security
  slug: realdatahq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: realdatahq-com
tags:
- Company
- Techstack
- Technographics
- Web Data
- Domains
- DNS
- MCP
website: https://realdatahq.com
---
