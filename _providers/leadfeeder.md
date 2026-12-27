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
  band_gated_from: agent-native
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
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Legacy Leadfeeder API providing access to accounts, leads, feeds and tracking scripts.
  name: Leadfeeder Legacy API
  slug: leadfeeder-legacy-api
- baseURL: https://api.leadfeeder.com
  baseurl_source: declared
  description: 'Leadfeeder API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Leadfeeder API
  slug: leadfeeder-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/leadfeeder/rate-limits/leadfeeder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadfeeder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadfeeder/plans/leadfeeder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadfeeder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadfeeder/rules/leadfeeder-rules.yml
  title: ''
  type: Spectral
  url: rules/leadfeeder-rules.yml
- group: design
  href: https://artifacts.apis.io/leadfeeder/json-ld/leadfeeder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadfeeder-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadfeeder/vocabulary/leadfeeder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadfeeder-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadfeeder/data-model/leadfeeder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadfeeder-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadfeeder/conventions/leadfeeder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadfeeder-conventions.yml
- group: auth
  href: https://artifacts.apis.io/leadfeeder/authentication/leadfeeder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadfeeder-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadfeeder/conformance/leadfeeder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadfeeder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadfeeder/llms/leadfeeder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadfeeder-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadfeeder/mcp/leadfeeder-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadfeeder-mcp.yml
- group: auth
  href: https://artifacts.apis.io/leadfeeder/well-known/leadfeeder-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadfeeder-help-security.txt
- group: agent
  href: https://artifacts.apis.io/leadfeeder/well-known/leadfeeder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadfeeder-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadfeeder/hosts/leadfeeder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadfeeder-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadfeeder/vendors/leadfeeder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadfeeder-vendors.yml
- group: build
  href: https://artifacts.apis.io/leadfeeder/packages/leadfeeder-packages.yml
  title: ''
  type: SDKs
  url: packages/leadfeeder-packages.yml
- group: build
  href: https://artifacts.apis.io/leadfeeder/packages/leadfeeder-packages.yml
  title: ''
  type: Packages
  url: packages/leadfeeder-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadfeeder.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.leadfeeder.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leadfeeder.com/
- group: auth
  title: ''
  type: Security
  url: https://www.leadfeeder.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadfeeder.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadfeeder.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ideas.leadfeeder.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.leadfeeder.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leadfeeder.com/api/public/getting-started-363633m0
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leadfeeder.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Leadfeeder
- group: auth
  href: https://artifacts.apis.io/leadfeeder/security/leadfeeder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadfeeder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadfeeder.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadfeeder/leadfeeder-mcp-plugin
coverage:
  checked: '2026-11-16'
  detail: Documentation exists but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://docs.leadfeeder.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Leadfeeder provides B2B website analytics that identify visiting companies, offering insights, prospect lists, and tools for targeted marketing and sales outreach. Their platform includes features like web visitor identification, company enrichment, AI-driven insights, and integration with CRM systems, helping businesses generate qualified leads and improve revenue.
image: https://images.ctfassets.net/ddoznp8df51r/Z523ZuDJwUcdDEDsTFMsZ/9a970d561150dec62d15c1b5f7238193/OG_-_2.png
json_schemas:
- name: DeleteV1TagsIdResponse
  property_count: 2
  slug: leadfeeder-delete-v1-tags-id-response
- name: GetAccountsAccountidWebsiteTrackingScriptResponse
  property_count: 3
  slug: leadfeeder-get-accounts-accountid-website-tracking-script-response
- name: GetExportRequests06Ac7D5634Fe11E580944Fbabdb782E1Response
  property_count: 4
  slug: leadfeeder-get-export-requests06-ac7-d5634-fe11-e580944-fbabdb782-e1-response
- name: PatchV1TagsIdResponse
  property_count: 9
  slug: leadfeeder-patch-v1-tags-id-response
- name: PostV1TagsRequest
  property_count: 1
  slug: leadfeeder-post-v1-tags-request
- name: PostV1TagsResponse
  property_count: 4
  slug: leadfeeder-post-v1-tags-response
jsonld:
- class_count: 10
  name: Leadfeeder Context
  property_count: 22
  slug: leadfeeder-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.leadfeeder.com requiring OAuth.
  name: Leadfeeder MCP Server
  slug: leadfeeder-mcp-yml
modified: '2026-11-15'
name: Leadfeeder
nav: Providers
network: true
overview: 'Leadfeeder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Analytics, Lead Generation, and Marketing.


  The Leadfeeder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leadfeeder''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Leadfeeder Plans Pricing
  plan_count: 4
  slug: leadfeeder-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Leadfeeder Rate Limits
  slug: leadfeeder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Leadfeeder API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 1
  slug: leadfeeder-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 48.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.14
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadfeeder/leadfeeder-2026-12-08T224120.png
security:
- kind: authentication
  name: Leadfeeder Authentication
  slug: leadfeeder-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Leadfeeder Domain Security
  slug: leadfeeder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leadfeeder
tags:
- Company
- B2B
- Analytics
- Lead Generation
- Marketing
website: https://leadfeeder.com/
---
