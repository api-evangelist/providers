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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.missinglinkz.io
  baseurl_source: declared
  description: HTTP surface of the MissingLinkz campaign link engine. Runs a preflight (build a UTM-tracked link, validate the destination and inspect the landing page for social sharing readiness), inspects destina
  name: MissingLinkz REST API
  slug: missinglinkz-io-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/missinglinkz-io/rate-limits/missinglinkz-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/missinglinkz-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/missinglinkz-io/plans/missinglinkz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/missinglinkz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/rules/missinglinkz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/missinglinkz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/json-ld/missinglinkz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/missinglinkz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/vocabulary/missinglinkz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/missinglinkz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/missinglinkz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/data-model/missinglinkz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/missinglinkz-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/missinglinkz-io/cli/missinglinkz-io-cli.yml
  title: ''
  type: CLI
  url: cli/missinglinkz-io-cli.yml
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/conventions/missinglinkz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/missinglinkz-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/missinglinkz-io/authentication/missinglinkz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/missinglinkz-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://missinglinkz.io/privacy/
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/lifecycle/missinglinkz-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/missinglinkz-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/errors/missinglinkz-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/missinglinkz-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/missinglinkz-io/conformance/missinglinkz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/missinglinkz-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/missinglinkz-io/overlays/missinglinkz-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/missinglinkz-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/missinglinkz-io/llms/missinglinkz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/missinglinkz-io-llms.txt
- group: build
  href: https://artifacts.apis.io/missinglinkz-io/mcp/missinglinkz-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/missinglinkz-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/missinglinkz-io/mcp/missinglinkz-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/missinglinkz-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/missinglinkz-io/hosts/missinglinkz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/missinglinkz-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/missinglinkz-io/integrations/missinglinkz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/missinglinkz-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/missinglinkz-io/vendors/missinglinkz-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/missinglinkz-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/missinglinkz-io/packages/missinglinkz-io-packages.yml
  title: ''
  type: SDKs
  url: packages/missinglinkz-io-packages.yml
- group: build
  href: https://artifacts.apis.io/missinglinkz-io/packages/missinglinkz-io-packages.yml
  title: ''
  type: Packages
  url: packages/missinglinkz-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/missinglinkz-io/security/missinglinkz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/missinglinkz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://missinglinkz.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://missinglinkz.io/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://missinglinkz.io/guide/
- group: docs
  title: ''
  type: APIReference
  url: https://missinglinkz.io/blog/campaign-link-validation-rest-api/
- group: company
  title: ''
  type: Blog
  url: https://missinglinkz.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://missinglinkz.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://missinglinkz.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://missinglinkz.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://missinglinkz.io/privacy/
created: '2026-12-25'
description: 'MissingLinkz is a pre-publish campaign link validator for marketing teams, developers and AI agents, built and operated by a UK sole trader trading as GoodVibeMarketer. It builds UTM-tracked links and checks the destination before a campaign goes live -- SSL, DNS resolution, redirect chains that strip UTM parameters, response time, Open Graph and Twitter Card tags, viewport, canonical URL and favicon -- and returns a go/no-go report. It ships as the mlz CLI on npm, a local stdio MCP server (mlz mcp), and a Bearer-authenticated REST API at api.missinglinkz.io. The provider states the service is in maintenance mode: the free tier, CLI, MCP server and API keep working, active development has stopped.'
image: https://missinglinkz.io/og-image.png
json_schemas:
- name: GetV1TaxonomyResponse
  property_count: 3
  slug: missinglinkz-io-get-v1-taxonomy-response
- name: PostV1LinksRequest
  property_count: 6
  slug: missinglinkz-io-post-v1-links-request
- name: PostV1PreflightRequest
  property_count: 4
  slug: missinglinkz-io-post-v1-preflight-request
- name: PostV1ReportsRequest
  property_count: 6
  slug: missinglinkz-io-post-v1-reports-request
- name: PostV1SeatsResponse
  property_count: 3
  slug: missinglinkz-io-post-v1-seats-response
- name: PostV1TaxonomyTermsRequest
  property_count: 2
  slug: missinglinkz-io-post-v1-taxonomy-terms-request
jsonld:
- class_count: 20
  name: Missinglinkz Io Context
  property_count: 21
  slug: missinglinkz-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 13 tools listed.
  name: MissingLinkz MCP Server
  slug: missinglinkz
modified: '2026-12-25'
name: MissingLinkz
nav: Providers
network: true
overview: 'MissingLinkz is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Company, Marketing, UTM, Link Validation, and Campaigns.


  The MissingLinkz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MissingLinkz''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: MissingLinkz Plans Pricing
  plan_count: 3
  slug: missinglinkz-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: MissingLinkz Rate Limits
  slug: missinglinkz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: MissingLinkz API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: missinglinkz-io-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 42.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.11
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 59.9
    discoverability: 71.7
    operational_transparency: 35.7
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
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MissingLinkz Authentication
  slug: missinglinkz-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MissingLinkz Domain Security
  slug: missinglinkz-io-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: enforce-a-utm-taxonomy
  slug: missinglinkz-io-enforce-a-utm-taxonomy
  url: https://artifacts.apis.io/missinglinkz-io/skills/missinglinkz-io-enforce-a-utm-taxonomy.md
- name: missinglinkz
  slug: missinglinkz-io-missinglinkz-provider-skill
  url: https://artifacts.apis.io/missinglinkz-io/skills/missinglinkz-io-missinglinkz-provider-skill.md
- name: preflight-a-campaign-link
  slug: missinglinkz-io-preflight-a-campaign-link
  url: https://artifacts.apis.io/missinglinkz-io/skills/missinglinkz-io-preflight-a-campaign-link.md
slug: missinglinkz-io
tags:
- Company
- Marketing
- UTM
- Link Validation
- Campaigns
- Open Graph
- MCP
- CLI
- AI Agents
website: https://missinglinkz.io/
---
