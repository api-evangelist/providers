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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: htmlkin.io Agentic Access
  operation_count: 4
  slug: htmlkin-io-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) that lets AI assistants publish, update, inspect and delete htmlkin.io sites and work with page comment threads. OAuth 2.1 sign-in in the browser, or an API '
  name: htmlkin.io MCP Server
  slug: htmlkin-io-mcp-server
- baseURL: https://htmlkin.io
  baseurl_source: declared
  description: The Pages API from htmlkin.io, for pages.
  name: htmlkin.io Pages API
  slug: htmlkin-io-pages-api
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/htmlkin-io/integrations/htmlkin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/htmlkin-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/htmlkin-io/agentic-access/htmlkin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/htmlkin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/htmlkin-io/rate-limits/htmlkin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/htmlkin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/htmlkin-io/plans/htmlkin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/htmlkin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/rules/htmlkin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/htmlkin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/json-ld/htmlkin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/htmlkin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/htmlkin-io/vocabulary/htmlkin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/htmlkin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/htmlkin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/data-model/htmlkin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/htmlkin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/conventions/htmlkin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/htmlkin-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/lifecycle/htmlkin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/htmlkin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/errors/htmlkin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/htmlkin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/htmlkin-io/conformance/htmlkin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htmlkin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/htmlkin-io/llms/htmlkin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/htmlkin-io-llms.txt
- group: build
  href: https://artifacts.apis.io/htmlkin-io/mcp/htmlkin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/htmlkin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/htmlkin-io/mcp/htmlkin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/htmlkin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/htmlkin-io/well-known/htmlkin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/htmlkin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/htmlkin-io/hosts/htmlkin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/htmlkin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/htmlkin-io/packages/htmlkin-io-packages.yml
  title: ''
  type: SDKs
  url: packages/htmlkin-io-packages.yml
- group: build
  href: https://artifacts.apis.io/htmlkin-io/packages/htmlkin-io-packages.yml
  title: ''
  type: Packages
  url: packages/htmlkin-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/htmlkin-io/authentication/htmlkin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/htmlkin-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://htmlkin.io/
- group: auth
  href: https://artifacts.apis.io/htmlkin-io/security/htmlkin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htmlkin-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://htmlkin.io/en/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://htmlkin.io/en/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://htmlkin.io/en/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://htmlkin.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://htmlkin.io/en/blog
- group: start
  title: ''
  type: Login
  url: https://htmlkin.io/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://htmlkin.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htmlkin.io/en/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://htmlkin.io/en/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://htmlkin.io/en/privacy-policy
created: '2026-12-25'
description: 'htmlkin.io is an instant HTML publishing service: upload a single HTML file, a site folder or a ZIP and get a public HTTPS link on its own {name}.htmlkin.io subdomain, with custom domains, PIN protection, visibility controls, lead forms and page comments. It offers a REST API and a hosted remote MCP server (OAuth or API key) so code, AI pipelines and assistants such as Claude, Cursor and ChatGPT can publish, update, inspect and delete sites, plus a Chrome browser extension that publishes HTML from AI chats.'
image: https://htmlkin.io/og-en.png?v=3
json_schemas:
- name: Deleted
  property_count: 2
  slug: htmlkin-io-deleted
- name: Page
  property_count: 10
  slug: htmlkin-io-page
jsonld:
- class_count: 3
  name: Htmlkin Io Context
  property_count: 13
  slug: htmlkin-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at htmlkin.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: htmlkin.io MCP Server
  slug: htmlkin-io-mcp-server
modified: '2026-12-25'
name: htmlkin.io
nav: Providers
network: true
overview: 'htmlkin.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Pages API, and 1 more. Tagged areas include Company, HTML Hosting, Static Site Hosting, Web Publishing, and MCP.


  The htmlkin.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  htmlkin.io''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: htmlkin.io Plans Pricing
  plan_count: 4
  slug: htmlkin-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: htmlkin.io Rate Limits
  slug: htmlkin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: htmlkin.io API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: htmlkin-io-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.35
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
    contract_quality: 83.7
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: htmlkin.io Authentication
  slug: htmlkin-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: htmlkin.io Domain Security
  slug: htmlkin-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: htmlkin-io-publish-html-site
  slug: htmlkin-io-publish-html-site
  url: https://artifacts.apis.io/htmlkin-io/skills/htmlkin-io-publish-html-site.md
slug: htmlkin-io
tags:
- Company
- HTML Hosting
- Static Site Hosting
- Web Publishing
- MCP
- AI Agents
- Developer Tools
website: https://htmlkin.io/
---
