---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Readient Agentic Access
  operation_count: 33
  slug: readient-dev-agentic-access
  summary_line: 33 operations · 12 acting
api_count: 1
apis:
- description: 'Anonymous remote MCP server over streamable HTTP with the same work as tools for an assistant: agent-readiness checks, crawler identification, the AI crawler registry, llms.txt and robots.txt generati'
  name: Readient MCP Server
  slug: readient-mcp-server
- baseURL: https://readient.dev
  baseurl_source: declared
  description: Who reads the web for AI, what each one does, and whether a visit is real.
  name: Readient AI agents API
  slug: readient-dev-ai-agents-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: Which agents came, what they read, and which ones proved who they are.
  name: Readient AI visits API
  slug: readient-dev-ai-visits-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: 'For what can only open an address: a browser, an agent, an image in a page.'
  name: Readient By a link alone API
  slug: readient-dev-by-a-link-alone-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: What moved in the standards agents use, read from the official sources. The same news as the [radar](https://readient.dev/radar).
  name: Readient Changes API
  slug: readient-dev-changes-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: 'Test any public website the way an AI agent visits it: 22 checks, with what we saw and what to do.'
  name: Readient Checks API
  slug: readient-dev-checks-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: Make what agents look for, from any public website.
  name: Readient Files and pages API
  slug: readient-dev-files-and-pages-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: The text of your pages, as agents read it.
  name: Readient Pages and search API
  slug: readient-dev-pages-and-search-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: Three choices, kept as robots.txt lines for every AI company, new ones included.
  name: Readient Rules for AI API
  slug: readient-dev-rules-for-ai-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: What we changed on your site when the standards moved, and the way back.
  name: Readient Updates API
  slug: readient-dev-updates-api
- baseURL: https://readient.dev
  baseurl_source: declared
  description: Add a site, connect it, and choose what agents get. From here on, every call needs a key.
  name: Readient Your sites API
  slug: readient-dev-your-sites-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/readient-dev/agentic-access/readient-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/readient-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/readient-dev/rate-limits/readient-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/readient-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/readient-dev/plans/readient-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readient-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/rules/readient-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/readient-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/json-ld/readient-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/readient-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/readient-dev/vocabulary/readient-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/readient-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/readient-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/data-model/readient-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/readient-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/readient-dev/changelog/readient-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/readient-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/conventions/readient-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/readient-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/conventions/readient-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/readient-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/readient-dev/sandbox/readient-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/readient-dev-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://readient.dev/docs#versions
- group: design
  href: https://artifacts.apis.io/readient-dev/lifecycle/readient-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/readient-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/errors/readient-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/readient-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/readient-dev/conformance/readient-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readient-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/readient-dev/llms/readient-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/readient-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/readient-dev/a2a/readient-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/readient-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/readient-dev/mcp/readient-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/readient-dev-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/readient-dev/well-known/readient-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readient-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/readient-dev/well-known/readient-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/readient-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/readient-dev/hosts/readient-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readient-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/readient-dev/integrations/readient-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/readient-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/readient-dev/vendors/readient-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/readient-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/readient-dev/packages/readient-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/readient-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/readient-dev/packages/readient-dev-packages.yml
  title: ''
  type: Packages
  url: packages/readient-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/readient-dev/authentication/readient-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/readient-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/readient-dev/security/readient-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/readient-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/readient-dev/security/readient-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readient-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://readient.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://readient.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://readient.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://readient.dev/install
- group: docs
  title: ''
  type: Documentation
  url: https://readient.dev/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://readient.dev/changelog
- group: start
  title: ''
  type: Login
  url: https://readient.dev/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://readient.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://readient.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://readient.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://readient.dev/security
- group: operate
  title: ''
  type: StatusPage
  url: https://readient.dev/status
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://readient.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://readient.dev/privacy
created: '2026-12-24'
description: Readient makes websites readable by AI agents. It tests any public site the way an agent visits it (22 checks with a fix for each gap), verifies AI crawlers by user agent, IP and signature, writes llms.txt and robots.txt files with rules for AI crawlers, and turns pages into Markdown. Installed on Cloudflare, WordPress, Vercel/Next.js, Netlify, Lovable, Node, Webflow or Shopify, it serves Markdown copies, search, an MCP server, agent skills and catalogs for a site, and records verified AI agent visits. It publishes an OpenAPI 3.1 REST API, an anonymous remote MCP server, an A2A agent card and an API catalog.
image: https://readient.dev/og.png
json_schemas:
- name: agent
  property_count: 12
  slug: readient-dev-agent
- name: change
  property_count: 12
  slug: readient-dev-change
- name: check
  property_count: 19
  slug: readient-dev-check
- name: page
  property_count: 11
  slug: readient-dev-page
- name: site
  property_count: 17
  slug: readient-dev-site
- name: visit
  property_count: 11
  slug: readient-dev-visit
jsonld:
- class_count: 34
  name: Readient Dev Context
  property_count: 136
  slug: readient-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at readient.dev over streamable HTTP; 10 tools listed.
  name: Readient MCP server
  slug: readient
modified: '2026-12-24'
name: Readient
nav: Providers
network: true
overview: 'Readient publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI agents API, AI visits API, By a link alone API, and 8 more. Tagged areas include Company, AI Agents, Agent Readiness, llms.txt, and Markdown.


  The Readient catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Readient''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 36 more developer resources.'
plans:
- name: Readient Plans Pricing
  plan_count: 2
  slug: readient-dev-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 10
  name: Readient Rate Limits
  slug: readient-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Readient API Rules
  rule_count: 74
  severity_counts:
    error: 62
    hint: 0
    info: 8
    warn: 4
  slug: readient-dev-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.09
  coverage:
    artifact_dirs: 28
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 82.7
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Readient Authentication
  slug: readient-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Readient Domain Security
  slug: readient-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Readient Vulnerability Disclosure
  slug: readient-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: check-website-agent-readiness
  slug: readient-dev-check-website-agent-readiness
  url: https://artifacts.apis.io/readient-dev/skills/readient-dev-check-website-agent-readiness.md
- name: manage-a-site
  slug: readient-dev-manage-a-site
  url: https://artifacts.apis.io/readient-dev/skills/readient-dev-manage-a-site.md
slug: readient-dev
tags:
- Company
- AI Agents
- Agent Readiness
- llms.txt
- Markdown
- Web Crawlers
- MCP
- Developer Tools
website: https://readient.dev/
---
