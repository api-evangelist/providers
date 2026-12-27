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
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 36.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.docreel.io/api/v1
  baseurl_source: declared
  description: 'List, create and re-record help guides, import existing videos, upload files, publish or roll back versions, follow draft, recording and check runs, and read or change the project''s voice, languages, '
  name: Docreel REST API
  slug: docreel-rest-api
- description: A remote streamable-HTTP MCP server that lets Claude, Cursor and other AI agents find, read, create, import and re-record help guides and manage the project, authenticated with a project API key, with
  name: Docreel MCP Server
  slug: docreel-mcp-server
artifact_total: 21
asyncapis:
- description: Signed POST deliveries Docreel sends to a project's https webhook URL. Authored by API Evangelist from https://docs.docreel.io/webhooks; Docreel does not publish an AsyncAPI document.
  name: Docreel Webhooks
  slug: docreel-io-webhooks-asyncapi
common:
- group: build
  href: https://artifacts.apis.io/docreel-io/integrations/docreel-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/docreel-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/docreel-io/rate-limits/docreel-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docreel-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docreel-io/plans/docreel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docreel-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/rules/docreel-io-rules.yml
  title: ''
  type: Spectral
  url: rules/docreel-io-rules.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/json-ld/docreel-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docreel-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/docreel-io/vocabulary/docreel-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docreel-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docreel-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/asyncapi/docreel-io-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/docreel-io-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/docreel-io/asyncapi/docreel-io-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/docreel-io-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/data-model/docreel-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docreel-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/components/docreel-io-components.yml
  title: ''
  type: Components
  url: components/docreel-io-components.yml
- group: build
  href: https://artifacts.apis.io/docreel-io/cli/docreel-io-cli.yml
  title: ''
  type: CLI
  url: cli/docreel-io-cli.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/conventions/docreel-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/docreel-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/docreel-io/authentication/docreel-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docreel-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/lifecycle/docreel-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docreel-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/errors/docreel-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docreel-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docreel-io/conformance/docreel-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docreel-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docreel-io/llms/docreel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docreel-io-llms.txt
- group: build
  href: https://artifacts.apis.io/docreel-io/mcp/docreel-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/docreel-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/docreel-io/mcp/docreel-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docreel-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/docreel-io/hosts/docreel-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docreel-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/docreel-io/vendors/docreel-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docreel-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/docreel-io/packages/docreel-io-packages.yml
  title: ''
  type: Packages
  url: packages/docreel-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/docreel-io/security/docreel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docreel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docreel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.docreel.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.docreel.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.docreel.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docreel.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.docreel.io/auth?mode=signup
- group: start
  title: ''
  type: Login
  url: https://app.docreel.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docreel.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docreel.io/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ocoya
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Ocoya/docreel-agent
- group: other
  title: ''
  type: Subprocessors
  url: https://www.docreel.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.docreel.io/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.docreel.io/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.docreel.io/legal/privacy
created: '2026-12-24'
description: Docreel, operated by UAB Ocoya (Vilnius, Lithuania), records help-center screenshots and narrated how-to videos from a customer's live web app from a one-sentence goal or an existing help article, then re-records them on every deploy, healing renamed buttons and holding back broken flows while stable embed links always serve the latest working version. It exposes a REST API, a remote MCP server (with a local stdio bridge), signed webhooks, a deploy hook and a TypeScript SDK and CLI on its Scale plan.
image: https://www.docreel.io/opengraph-image.png?opengraph-image.43h9jr53xfval.png
json_schemas:
- name: GetGuidesIdResponse
  property_count: 6
  slug: docreel-io-get-guides-id-response
- name: GetRunsIdResponse
  property_count: 12
  slug: docreel-io-get-runs-id-response
- name: PatchProjectRequest
  property_count: 7
  slug: docreel-io-patch-project-request
- name: PostGuidesImportRequest
  property_count: 12
  slug: docreel-io-post-guides-import-request
- name: PostGuidesRequest
  property_count: 5
  slug: docreel-io-post-guides-request
- name: PostUploadsResponse
  property_count: 8
  slug: docreel-io-post-uploads-response
jsonld:
- class_count: 29
  name: Docreel Io Context
  property_count: 62
  slug: docreel-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.docreel.io over streamable HTTP requiring an API key; 14 tools listed.
  name: Docreel MCP server
  slug: docreel-mcp-server
modified: '2026-12-25'
name: Docreel
nav: Providers
network: true
overview: 'Docreel is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Documentation, Help Center, Video, and Screenshots.


  The Docreel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Docreel''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Docreel Plans Pricing
  plan_count: 3
  slug: docreel-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Docreel Rate Limits
  slug: docreel-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Docreel API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: docreel-io-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 40.5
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
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Docreel Authentication
  slug: docreel-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Docreel Domain Security
  slug: docreel-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: create-and-publish-guide
  slug: docreel-io-create-and-publish-guide
  url: https://artifacts.apis.io/docreel-io/skills/docreel-io-create-and-publish-guide.md
- name: docreel
  slug: docreel-io-docreel-provider-skill
  url: https://artifacts.apis.io/docreel-io/skills/docreel-io-docreel-provider-skill.md
- name: import-video-guide
  slug: docreel-io-import-video-guide
  url: https://artifacts.apis.io/docreel-io/skills/docreel-io-import-video-guide.md
- name: rerecord-after-deploy
  slug: docreel-io-rerecord-after-deploy
  url: https://artifacts.apis.io/docreel-io/skills/docreel-io-rerecord-after-deploy.md
- name: roll-back-guide-version
  slug: docreel-io-roll-back-guide-version
  url: https://artifacts.apis.io/docreel-io/skills/docreel-io-roll-back-guide-version.md
slug: docreel-io
tags:
- Company
- Documentation
- Help Center
- Video
- Screenshots
- Automation
- MCP
- Developer Tools
website: https://www.docreel.io/
---
