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
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Convalytics Agentic Access
  operation_count: 7
  slug: convalytics-dev-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.convalytics.dev
  baseurl_source: declared
  description: Send events and page views
  name: Convalytics Ingest API
  slug: convalytics-dev-ingest-api
- baseURL: https://api.convalytics.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Discovery and health
  name: Convalytics Meta API
  slug: convalytics-dev-meta-api
- baseURL: https://api.convalytics.dev
  baseurl_source: declared
  description: Create unclaimed projects
  name: Convalytics Provision API
  slug: convalytics-dev-provision-api
- baseURL: https://api.convalytics.dev
  baseurl_source: declared
  description: Confirm pipeline is working
  name: Convalytics Verify API
  slug: convalytics-dev-verify-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/convalytics-dev/capabilities/convalytics-dev-capability-edges.yml
  title: Convalytics Business Capability Map
  type: CapabilityMap
  url: capabilities/convalytics-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/convalytics-dev/agentic-access/convalytics-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convalytics-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/convalytics-dev/rate-limits/convalytics-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convalytics-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convalytics-dev/plans/convalytics-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convalytics-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/rules/convalytics-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/convalytics-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/json-ld/convalytics-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convalytics-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/convalytics-dev/vocabulary/convalytics-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convalytics-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/convalytics-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/data-model/convalytics-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/convalytics-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/convalytics-dev/cli/convalytics-dev-cli.yml
  title: ''
  type: CLI
  url: cli/convalytics-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/convalytics-dev/changelog/convalytics-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/convalytics-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/conventions/convalytics-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convalytics-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convalytics-dev/security/convalytics-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/convalytics-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/convalytics-dev/authentication/convalytics-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convalytics-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/lifecycle/convalytics-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convalytics-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/errors/convalytics-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convalytics-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/convalytics-dev/conformance/convalytics-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convalytics-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/convalytics-dev/overlays/convalytics-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/convalytics-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/convalytics-dev/llms/convalytics-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convalytics-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/convalytics-dev/a2a/convalytics-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/convalytics-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/convalytics-dev/mcp/convalytics-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/convalytics-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/convalytics-dev/mcp/convalytics-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convalytics-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/convalytics-dev/well-known/convalytics-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/convalytics-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/convalytics-dev/well-known/convalytics-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convalytics-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/convalytics-dev/hosts/convalytics-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convalytics-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/convalytics-dev/integrations/convalytics-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convalytics-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convalytics-dev/vendors/convalytics-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convalytics-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/convalytics-dev/packages/convalytics-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/convalytics-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/convalytics-dev/packages/convalytics-dev-packages.yml
  title: ''
  type: Packages
  url: packages/convalytics-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://convalytics.dev/
- group: auth
  href: https://artifacts.apis.io/convalytics-dev/security/convalytics-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/convalytics-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/convalytics-dev/security/convalytics-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convalytics-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://convalytics.dev/llms-full.txt
- group: company
  title: ''
  type: Blog
  url: https://convalytics.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://convalytics.dev/pricing.md
- group: company
  title: ''
  type: About
  url: https://convalytics.dev/about
- group: operate
  title: ''
  type: Support
  url: https://convalytics.dev/contact
- group: operate
  title: ''
  type: Issues
  url: https://github.com/Dan-Cleary/convalytics/issues
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Dan-Cleary/convalytics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convalytics.dev/privacy
- group: other
  href: https://artifacts.apis.io/convalytics-dev/privacy/convalytics-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convalytics-dev-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://convalytics.dev/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Convalytics is a free web and product analytics platform built specifically for apps running on Convex, operated by Tethered Software Inc. (sole founder and maintainer Dan Cleary). It combines website traffic analytics (page views, sessions, referrers, UTM campaigns) with in-app product event tracking, user identification, retention and funnel dashboards, and CSV export. Events are sent from a Convex backend component (convalytics-dev on npm), a browser auto-tracking script, or an HTTP API, and setup is agent-first via `npx convalytics init`. It publishes an OpenAPI spec, llms.txt, an MCP server and Free, Solo ($29/mo) and Pro ($99/mo) plans.
image: https://convalytics.dev/og.png
json_schemas:
- name: BatchResult
  property_count: 3
  slug: convalytics-dev-batch-result
- name: IngestEvent
  property_count: 10
  slug: convalytics-dev-ingest-event
jsonld:
- class_count: 4
  name: Convalytics Dev Context
  property_count: 19
  slug: convalytics-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.convalytics.dev over streamable HTTP requiring an API key; 15 tools listed.
  name: Convalytics MCP Server
  slug: convalytics
modified: '2026-11-04'
name: Convalytics
nav: Providers
network: true
overview: 'Convalytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ingest API, Meta API, Provision API, and 1 more. Tagged areas include Company, Analytics, Product Analytics, Web Analytics, and Convex.


  The Convalytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Convalytics'' developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, support, and 35 more developer resources.'
plans:
- name: Convalytics Plans Pricing
  plan_count: 3
  slug: convalytics-dev-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Convalytics Rate Limits
  slug: convalytics-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Convalytics API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: convalytics-dev-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.37
  coverage:
    artifact_dirs: 33
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Convalytics Authentication
  slug: convalytics-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Convalytics Domain Security
  slug: convalytics-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Convalytics Vulnerability Disclosure
  slug: convalytics-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: browser-auto-tracking
  slug: convalytics-dev-browser-auto-tracking
  url: https://artifacts.apis.io/convalytics-dev/skills/convalytics-dev-browser-auto-tracking.md
- name: bulk-ingest
  slug: convalytics-dev-bulk-ingest
  url: https://artifacts.apis.io/convalytics-dev/skills/convalytics-dev-bulk-ingest.md
- name: provision-and-track
  slug: convalytics-dev-provision-and-track
  url: https://artifacts.apis.io/convalytics-dev/skills/convalytics-dev-provision-and-track.md
slug: convalytics-dev
tags:
- Company
- Analytics
- Product Analytics
- Web Analytics
- Convex
- Event Tracking
- MCP
- Developer Tools
website: https://convalytics.dev/
---
