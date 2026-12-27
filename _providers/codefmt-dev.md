---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: codefmt Agentic Access
  operation_count: 4
  slug: codefmt-dev-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://codefmt.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Ask API from codefmt — 1 operation(s) for ask.
  name: codefmt Ask API
  slug: codefmt-dev-ask-api
- baseURL: https://codefmt.dev
  baseurl_source: declared
  description: The Format API from codefmt — 1 operation(s) for format.
  name: codefmt Format API
  slug: codefmt-dev-format-api
- baseURL: https://codefmt.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from codefmt — 1 operation(s) for health.
  name: codefmt Health API
  slug: codefmt-dev-health-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/codefmt-dev/capabilities/codefmt-dev-capability-edges.yml
  title: codefmt Business Capability Map
  type: CapabilityMap
  url: capabilities/codefmt-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codefmt-dev/agentic-access/codefmt-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codefmt-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codefmt-dev/rate-limits/codefmt-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codefmt-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codefmt-dev/plans/codefmt-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codefmt-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/rules/codefmt-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/codefmt-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/json-ld/codefmt-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codefmt-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/codefmt-dev/vocabulary/codefmt-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codefmt-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codefmt-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/data-model/codefmt-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codefmt-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/conventions/codefmt-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codefmt-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/conventions/codefmt-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codefmt-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codefmt-dev/security/codefmt-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/codefmt-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codefmt-dev/authentication/codefmt-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codefmt-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/codefmt-dev/lifecycle/codefmt-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/codefmt-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/lifecycle/codefmt-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codefmt-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/errors/codefmt-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codefmt-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codefmt-dev/conformance/codefmt-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codefmt-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/codefmt-dev/overlays/codefmt-dev-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codefmt-dev-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codefmt-dev/llms/codefmt-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codefmt-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/codefmt-dev/a2a/codefmt-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codefmt-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/codefmt-dev/mcp/codefmt-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codefmt-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codefmt-dev/mcp/codefmt-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codefmt-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codefmt-dev/well-known/codefmt-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codefmt-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/codefmt-dev/well-known/codefmt-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codefmt-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/codefmt-dev/hosts/codefmt-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codefmt-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/codefmt-dev/integrations/codefmt-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codefmt-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codefmt-dev/vendors/codefmt-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codefmt-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/codefmt-dev/packages/codefmt-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/codefmt-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/codefmt-dev/packages/codefmt-dev-packages.yml
  title: ''
  type: Packages
  url: packages/codefmt-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://codefmt.dev/
- group: auth
  href: https://artifacts.apis.io/codefmt-dev/security/codefmt-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codefmt-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codefmt-dev/security/codefmt-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codefmt-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://codefmt.dev/platforms
- group: docs
  title: ''
  type: APIReference
  url: https://codefmt.dev/api/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://codefmt.dev/llms.txt
- group: company
  title: ''
  type: About
  url: https://codefmt.dev/about
- group: operate
  title: ''
  type: Support
  url: https://codefmt.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://codefmt.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codefmt.dev/privacy
- group: build
  title: ''
  type: BrowserExtension
  url: https://chromewebstore.google.com/detail/codefmt-%E2%80%94-code-formatter/achmdbkihaafakccociipoknoaehnofb
- group: build
  title: ''
  type: BrowserExtension
  url: https://addons.mozilla.org/en-US/firefox/addon/codefmt/
- group: other
  href: https://artifacts.apis.io/codefmt-dev/privacy/codefmt-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codefmt-dev-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://codefmt.dev/.well-known/agent-skills/index.json
created: '2026-11-04'
description: codefmt (codefmt.dev) is a free online code formatter and linter built for automation-platform code steps in Zapier, n8n, Pipedream, Make and HubSpot Data Hub, plus a dedicated zero-setup HubL linter for HubSpot CMS templates and a JSON formatter/repair tool. It wraps snippets in each platform's runtime shell so top-level await, bare return and injected globals parse cleanly, formatting JavaScript/TypeScript with Biome and Python with Ruff. It ships as a web app, Chrome and Firefox extensions, and a no-auth HTTP format API (OpenAPI), MCP server and A2A agent; there are no accounts and no tracking cookies.
image: https://codefmt.dev/favicon.svg
json_schemas:
- name: AskResponse
  property_count: 5
  slug: codefmt-dev-ask-response
- name: FormatRequest
  property_count: 12
  slug: codefmt-dev-format-request
- name: FormatResponse
  property_count: 6
  slug: codefmt-dev-format-response
- name: Health
  property_count: 2
  slug: codefmt-dev-health
jsonld:
- class_count: 17
  name: Codefmt Dev Context
  property_count: 95
  slug: codefmt-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at codefmt.dev over streamable HTTP; 3 tools listed.
  name: codefmt MCP server
  slug: codefmt
modified: '2026-11-04'
name: codefmt
nav: Providers
network: true
overview: 'codefmt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ask API, Format API, and Health API. Tagged areas include Company, Code Formatting, Linting, HubL, and HubSpot.


  The codefmt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  codefmt''s developer surface includes authentication, documentation, API reference, support, engineering blog, and 38 more developer resources.'
plans:
- name: codefmt Plans Pricing
  plan_count: 1
  slug: codefmt-dev-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: codefmt Rate Limits
  slug: codefmt-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: codefmt API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: codefmt-dev-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.59
  coverage:
    artifact_dirs: 32
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: codefmt Authentication
  slug: codefmt-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: codefmt Domain Security
  slug: codefmt-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: codefmt Vulnerability Disclosure
  slug: codefmt-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: format-code
  slug: format-code
slug: codefmt-dev
tags:
- Company
- Code Formatting
- Linting
- HubL
- HubSpot
- Zapier
- n8n
- Automation
- Developer Tools
- MCP
website: https://codefmt.dev/
---
