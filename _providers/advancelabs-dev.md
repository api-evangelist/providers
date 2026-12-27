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
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 39.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://advancelabs.dev
  baseurl_source: declared
  description: 'Keyless HTTP endpoints behind the free AEO Toolkit browser tools: a technical SEO and AEO audit that returns a graded JSON report for one URL, an E-E-A-T scan, an llms.txt generator, a GA4 and Search '
  name: AEO Toolkit HTTP API
  slug: aeo-toolkit-http-api
- description: Hosted, keyless, read-only Streamable-HTTP MCP server for AEO audits, checking whether AI answer engines cite a site for given prompts, competitor visibility, link prospecting, brand mentions, contact
  name: AEO Research MCP Server
  slug: aeo-research-mcp
- description: 'Hosted Streamable-HTTP MCP server tied to an AEO Toolkit account: Search Console, GA4 and Bing Webmaster data, AI visibility checks saved to the dashboard, project management, keyword and Google rank '
  name: AEO Toolkit MCP Server
  slug: aeo-toolkit-mcp
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/advancelabs-dev/rate-limits/advancelabs-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advancelabs-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advancelabs-dev/plans/advancelabs-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advancelabs-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/rules/advancelabs-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/advancelabs-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/json-ld/advancelabs-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/advancelabs-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/vocabulary/advancelabs-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/advancelabs-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/advancelabs-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/data-model/advancelabs-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/advancelabs-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/advancelabs-dev/changelog/advancelabs-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/advancelabs-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/conventions/advancelabs-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advancelabs-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/advancelabs-dev/authentication/advancelabs-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advancelabs-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/advancelabs-dev/scopes/advancelabs-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/advancelabs-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://advancelabs.dev/docs/aeo-toolkit/reference/tools
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/lifecycle/advancelabs-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/advancelabs-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/advancelabs-dev/conformance/advancelabs-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advancelabs-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/advancelabs-dev/llms/advancelabs-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advancelabs-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/advancelabs-dev/mcp/advancelabs-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/advancelabs-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/advancelabs-dev/well-known/advancelabs-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advancelabs-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/advancelabs-dev/hosts/advancelabs-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/advancelabs-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/advancelabs-dev/integrations/advancelabs-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/advancelabs-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/advancelabs-dev/vendors/advancelabs-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/advancelabs-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/advancelabs-dev/packages/advancelabs-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/advancelabs-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/advancelabs-dev/packages/advancelabs-dev-packages.yml
  title: ''
  type: Packages
  url: packages/advancelabs-dev-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.advancelabs.dev
- group: auth
  href: https://artifacts.apis.io/advancelabs-dev/security/advancelabs-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advancelabs-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advancelabs.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.advancelabs.dev
- group: docs
  title: ''
  type: APIReference
  url: https://advancelabs.dev/docs/aeo-toolkit/reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://advancelabs.dev/docs/aeo-toolkit/guides/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Advance-Labs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advancelabs.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aeo.advancelabs.dev/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://aeo.advancelabs.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://aeo.advancelabs.dev/login
- group: operate
  title: ''
  type: Roadmap
  url: https://aeo.advancelabs.dev/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://aeo.advancelabs.dev/changelog
- group: operate
  title: ''
  type: Support
  url: https://advancelabs.dev/tools/contact
- group: company
  title: ''
  type: Blog
  url: https://advancelabs.dev/guides
- group: agent
  title: ''
  type: LLMsTxt
  url: https://advancelabs.dev/llms.txt
- group: company
  title: ''
  type: About
  url: https://advancelabs.dev/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://advancelabs.dev/privacy
created: '2026-12-24'
description: 'Advance Labs Inc. is an independent software studio in London, Ontario, Canada (CBCA corporation 1799736-1) that builds open-source software for the agent era. Its AEO Toolkit is an open-core answer-engine optimization (AEO/GEO) suite: free browser audit tools backed by a keyless HTTP audit endpoint, two hosted Streamable-HTTP MCP servers (the keyless, read-only AEO Research server and the account-signed AEO Toolkit server using OAuth), Apache-2.0 npm packages for the scoring engine, a Chrome extension and agent skills. This record was harvested from the MCP Registry entry dev.advancelabs/aeo-backlink, retitled ''AEO Research (moved)'' when it was folded into dev.advancelabs/aeo-research.'
image: https://advancelabs.dev/opengraph-image?1f7f1e071ab7cd3d
json_schemas:
- name: GetApiAppProjectsProjectidExportResponse
  property_count: 1
  slug: advancelabs-dev-get-api-app-projects-projectid-export-response
- name: PostApiAuditTechnicalRequest
  property_count: 1
  slug: advancelabs-dev-post-api-audit-technical-request
jsonld:
- class_count: 2
  name: Advancelabs Dev Context
  property_count: 2
  slug: advancelabs-dev-context
layout: provider
mcp_servers:
- description: ''
  name: Advance Labs MCP Server
  slug: mcp
- description: ''
  name: Advance Labs MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: Advance Labs
nav: Providers
network: true
overview: 'Advance Labs is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including AEO Toolkit HTTP API, and 2 more. Tagged areas include Company, Answer Engine Optimization, SEO, MCP, and AI Visibility.


  The Advance Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Advance Labs'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 33 more developer resources.'
plans:
- name: Advance Labs Plans Pricing
  plan_count: 3
  slug: advancelabs-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Advance Labs Rate Limits
  slug: advancelabs-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Advance Labs API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: advancelabs-dev-rules
scopes:
- name: Advance Labs Scopes
  scope_count: 1
  slug: advancelabs-dev-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 50.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 59.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Advance Labs Authentication
  slug: advancelabs-dev-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Advance Labs Domain Security
  slug: advancelabs-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: advancelabs-dev-run-technical-audit
  slug: advancelabs-dev-run-technical-audit
  url: https://artifacts.apis.io/advancelabs-dev/skills/advancelabs-dev-run-technical-audit.md
slug: advancelabs-dev
tags:
- Company
- Answer Engine Optimization
- SEO
- MCP
- AI Visibility
- Open Source
- Agent Skills
- Canada
website: https://advancelabs.dev/
---
