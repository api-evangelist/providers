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
  band: agent-ready
  band_gated_from: agent-native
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 40.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://pristan.io/api/v1
  baseurl_source: declared
  description: 'Pristan API v1 checks, fixes, publishes and hosts AI-built websites: start a website check and poll its result, apply automatic fixes, create a 7-day preview site with a claim link, upload, publish an'
  name: Pristan API
  slug: pristan-api
- description: Remote Streamable HTTP MCP server for AI assistants. The no-account address https://pristan.io/mcp checks a website, reads a finished check, lists plans, suggests web addresses and puts a checked page
  name: Pristan MCP Server
  slug: pristan-mcp
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/pristan-io/rate-limits/pristan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pristan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pristan-io/plans/pristan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pristan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/rules/pristan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pristan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/json-ld/pristan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pristan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pristan-io/vocabulary/pristan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pristan-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pristan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/data-model/pristan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pristan-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pristan-io/changelog/pristan-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pristan-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/conventions/pristan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pristan-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/pristan-io/sandbox/pristan-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pristan-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pristan-io/authentication/pristan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pristan-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pristan-io/scopes/pristan-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pristan-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/lifecycle/pristan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pristan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/errors/pristan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pristan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pristan-io/conformance/pristan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pristan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pristan-io/llms/pristan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pristan-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pristan-io/mcp/pristan-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pristan-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pristan-io/mcp/pristan-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pristan-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pristan-io/well-known/pristan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pristan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pristan-io/hosts/pristan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pristan-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pristan-io/integrations/pristan-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pristan-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://pristan.io/
- group: auth
  href: https://artifacts.apis.io/pristan-io/security/pristan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pristan-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pristan.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://pristan.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://pristan.io/publish
- group: commercial
  title: ''
  type: Pricing
  url: https://pristan.io/pricing
- group: start
  title: ''
  type: Login
  url: https://pristan.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://pristan.io/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pristan.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pristan.io/legal
- group: operate
  title: ''
  type: StatusPage
  url: https://pristan.io/status
- group: other
  title: ''
  type: Subprocessors
  url: https://pristan.io/legal
- group: other
  title: ''
  type: DataResidency
  url: https://pristan.io/legal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pristan.io/legal
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pristan.io/legal
- group: other
  title: ''
  type: NoticeAndAction
  url: https://pristan.io/terms
created: '2026-12-25'
description: Pristan, run by JJTA Consulting d.o.o. in Slovenia, checks websites made with ChatGPT, Claude, Grok or other AI assistants against the rules that apply in the owner's country (privacy, cookies, legal notice, accessibility), fixes what it can automatically, and hosts the result on the owner's own web address. It offers a bearer-key REST API (Pristan API v1) for checks, sites, versions, domains, forms, consents and webhooks, plus a remote MCP server for AI assistants that can check a page and put a preview online, with payments always kept on Pristan itself.
image: https://pristan.io/og-image.png
json_schemas:
- name: GetChecksIdResponse
  property_count: 1
  slug: pristan-io-get-checks-id-response
- name: PostChecksIdFixResponse
  property_count: 1
  slug: pristan-io-post-checks-id-fix-response
- name: PostChecksRequest
  property_count: 2
  slug: pristan-io-post-checks-request
- name: PostChecksResponse
  property_count: 1
  slug: pristan-io-post-checks-response
jsonld:
- class_count: 5
  name: Pristan Io Context
  property_count: 3
  slug: pristan-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pristan.io over streamable HTTP; 6 tools listed.
  name: Pristan MCP Server
  slug: pristan
modified: '2026-12-25'
name: Pristan
nav: Providers
network: true
overview: 'Pristan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Website Hosting, Website Compliance, AI Website Builder, and MCP.


  The Pristan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pristan''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, support, and 30 more developer resources.'
plans:
- name: Pristan Plans Pricing
  plan_count: 4
  slug: pristan-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Pristan Rate Limits
  slug: pristan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pristan API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pristan-io-rules
scopes:
- name: Pristan Scopes
  scope_count: 1
  slug: pristan-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    base: 46.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pristan Authentication
  slug: pristan-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Pristan Domain Security
  slug: pristan-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: check-and-fix-website
  slug: pristan-io-check-and-fix-website
  url: https://artifacts.apis.io/pristan-io/skills/pristan-io-check-and-fix-website.md
- name: publish-preview-site
  slug: pristan-io-publish-preview-site
  url: https://artifacts.apis.io/pristan-io/skills/pristan-io-publish-preview-site.md
slug: pristan-io
tags:
- Company
- Website Hosting
- Website Compliance
- AI Website Builder
- MCP
- Privacy
- Cookies
- Accessibility
- Web Publishing
website: https://pristan.io/
---
