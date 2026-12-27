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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Cloudbrowser Agentic Access
  operation_count: 29
  slug: cloudbrowser-tv-agentic-access
  summary_line: 29 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: 'Viewer-origin Live View session endpoints: exchange a viewer ticket, refresh and log out a viewer session.'
  name: Cloudbrowser B API
  slug: cloudbrowser-tv-b-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: 'Stripe-backed billing: status, checkout, customer portal, upgrade preview and plan changes for a workspace.'
  name: Cloudbrowser Billing API
  slug: cloudbrowser-tv-billing-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: Create, list, read, update, pause, resume, restart, fork and delete persistent browsers; manage CDP/Live View grants, preferences, network policy and egress proxies.
  name: Cloudbrowser Browsers API
  slug: cloudbrowser-tv-browsers-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: 'Browser library: list owned and shared browsers, accept or remove shared browsers and issue library viewer tickets.'
  name: Cloudbrowser Library API
  slug: cloudbrowser-tv-library-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: Poll asynchronous lifecycle operations (create, pause, resume, restart, fork) by operation ID.
  name: Cloudbrowser Operations API
  slug: cloudbrowser-tv-operations-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: Read workspace usage, quota and reset times, and concurrency.
  name: Cloudbrowser Usage API
  slug: cloudbrowser-tv-usage-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: Read the signed-in account capabilities, available browser types and managed countries.
  name: Cloudbrowser Me API
  slug: cloudbrowser-tv-me-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: 'Guest playground sessions: start, open a URL, ticket, claim, end and share links for a time-limited browser.'
  name: Cloudbrowser Playground API
  slug: cloudbrowser-tv-playground-api
- baseURL: https://cloudbrowser.tv/api/v1
  baseurl_source: declared
  description: Open or act on a temporary playground share link.
  name: Cloudbrowser Playground Share API
  slug: cloudbrowser-tv-playground-share-api
- description: Hosted MCP server (Streamable HTTP) exposing workspace browser management and Playwright browser tools against a persistent Chrome profile; authorized with an API token or OAuth (browsers:read, browse
  name: Cloudbrowser MCP
  slug: cloudbrowser-tv-mcp
artifact_total: 31
common:
- group: start
  href: https://artifacts.apis.io/cloudbrowser-tv/sandbox/cloudbrowser-tv-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cloudbrowser-tv-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cloudbrowser-tv/mcp/cloudbrowser-tv-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudbrowser-tv-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/cloudbrowser-tv/finops/cloudbrowser-tv-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudbrowser-tv-finops.yml
- group: build
  href: https://artifacts.apis.io/cloudbrowser-tv/integrations/cloudbrowser-tv-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudbrowser-tv-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudbrowser.tv/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://cloudbrowser.tv/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudbrowser.tv/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloudbrowser.tv/changelog
- group: agent
  href: https://artifacts.apis.io/cloudbrowser-tv/agentic-access/cloudbrowser-tv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudbrowser-tv-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cloudbrowser-tv/plans/cloudbrowser-tv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudbrowser-tv-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/rules/cloudbrowser-tv-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudbrowser-tv-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/json-ld/cloudbrowser-tv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudbrowser-tv-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/vocabulary/cloudbrowser-tv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudbrowser-tv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudbrowser-tv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/data-model/cloudbrowser-tv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudbrowser-tv-data-model.yml
- group: build
  href: https://artifacts.apis.io/cloudbrowser-tv/cli/cloudbrowser-tv-cli.yml
  title: ''
  type: CLI
  url: cli/cloudbrowser-tv-cli.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/conventions/cloudbrowser-tv-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudbrowser-tv-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/conventions/cloudbrowser-tv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudbrowser-tv-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudbrowser-tv/authentication/cloudbrowser-tv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudbrowser-tv-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/errors/cloudbrowser-tv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudbrowser-tv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudbrowser-tv/conformance/cloudbrowser-tv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudbrowser-tv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudbrowser-tv/llms/cloudbrowser-tv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudbrowser-tv-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudbrowser-tv/hosts/cloudbrowser-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudbrowser-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudbrowser-tv/vendors/cloudbrowser-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudbrowser-tv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudbrowser-tv/security/cloudbrowser-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudbrowser-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudbrowser.tv
- group: docs
  title: ''
  type: Documentation
  url: https://cloudbrowser.tv/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloudbrowser.tv/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudbrowser.tv/pricing
- group: company
  title: ''
  type: Blog
  url: https://cloudbrowser.tv/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudbrowser.tv/docs/quickstart
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cloudbrowser.tv/.well-known/agent-skills/index.json
- group: start
  title: ''
  type: Login
  url: https://cloudbrowser.tv/browsers
created: '2026-11-02'
description: Cloudbrowser runs persistent, isolated cloud Chrome browsers (plus Edge, Chromium and Brave) for AI agents and people, with saved login state that survives pause and resume, forking of paused profiles, CDP automation links and full-desktop Live View sharing. Workspaces manage browsers through the console, a REST API described by a published OpenAPI 3.1 contract, a released Go CLI, and a hosted MCP server at cloudbrowser.tv/mcp authorized by scoped API tokens or OAuth. Plans are priced by browser-hours and concurrency.
finops:
- has_sources: true
  method: derived
  name: Cloudbrowser Finops
  primary_unit: subscription
  service_category: ''
  slug: cloudbrowser-tv-finops
  template: false
image: https://cloudbrowser.tv/icon.svg
json_schemas:
- name: BrowserLibraryEntry
  property_count: 15
  slug: cloudbrowser-tv-browser-library-entry
- name: Browser
  property_count: 10
  slug: cloudbrowser-tv-browser
- name: ExchangeViewerTicket
  property_count: 1
  slug: cloudbrowser-tv-exchange-viewer-ticket
- name: LiveViewGrant
  property_count: 19
  slug: cloudbrowser-tv-live-view-grant
- name: OpenPlaygroundUrl
  property_count: 2
  slug: cloudbrowser-tv-open-playground-url
- name: Operation
  property_count: 4
  slug: cloudbrowser-tv-operation
- name: PlaygroundLinkChange
  property_count: 2
  slug: cloudbrowser-tv-playground-link-change
- name: TemporaryShareCredential
  property_count: 1
  slug: cloudbrowser-tv-temporary-share-credential
- name: UpdateLiveViewGrant
  property_count: 2
  slug: cloudbrowser-tv-update-live-view-grant
- name: Usage
  property_count: 19
  slug: cloudbrowser-tv-usage
- name: ViewerSessionReceipt
  property_count: 4
  slug: cloudbrowser-tv-viewer-session-receipt
- name: ViewerSession
  property_count: 10
  slug: cloudbrowser-tv-viewer-session
jsonld:
- class_count: 19
  name: Cloudbrowser Tv Context
  property_count: 66
  slug: cloudbrowser-tv-context
layout: provider
mcp_servers:
- description: Hosted Cloudbrowser MCP server (Streamable HTTP) for operating persistent workspace Chrome browsers with Playwright tools; follow the same tab in Live View.
  name: Cloudbrowser MCP
  slug: cloudbrowser-mcp
modified: '2026-12-11'
name: Cloudbrowser
nav: Providers
network: true
overview: 'Cloudbrowser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including B API, Billing API, Browsers API, and 7 more. Tagged areas include Artificial Intelligence, Browser, Cloud, Chrome, and Automation.


  The Cloudbrowser catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudbrowser''s developer surface includes sandbox, changelog, CLI, authentication, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: Cloudbrowser Plans Pricing
  plan_count: 4
  slug: cloudbrowser-tv-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Cloudbrowser API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 5
  slug: cloudbrowser-tv-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.99
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 64.4
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cloudbrowser Authentication
  slug: cloudbrowser-tv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloudbrowser Domain Security
  slug: cloudbrowser-tv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: cloudbrowser-tv-general
  slug: cloudbrowser-tv-general
  url: https://artifacts.apis.io/cloudbrowser-tv/skills/cloudbrowser-tv-general.md
slug: cloudbrowser-tv
tags:
- Artificial Intelligence
- Browser
- Cloud
- Chrome
- Automation
website: https://cloudbrowser.tv
---
