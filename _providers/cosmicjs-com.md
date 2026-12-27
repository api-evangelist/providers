---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Cosmic Agentic Access
  operation_count: 21
  slug: cosmicjs-com-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- description: REST endpoints for talking to an existing Cosmic AI agent on dapi.cosmicjs.com - send messages (Personal Access Token, optional SSE stream), trigger an agent via its per-agent webhook secret, and list
  name: Cosmic Agent Messages API
  slug: cosmic-agent-messages-api
- description: Hosted Model Context Protocol server giving AI clients Bucket access (objects, media, types, AI generation) at mcp.cosmicjs.com/v1/buckets/{bucket-slug}, plus an agent signup server at mcp.cosmicjs.co
  name: Cosmic MCP Server
  slug: cosmic-mcp-server
- baseURL: https://api.cosmicjs.com/v3
  baseurl_source: declared
  description: Content Blocks configured on the Bucket.
  name: Cosmic Blocks API
  slug: cosmicjs-com-blocks-api
- baseURL: https://api.cosmicjs.com/v3
  baseurl_source: declared
  description: Media are the images, files, and documents in a Bucket. Upload is served by workers.cosmicjs.com and is not part of this document.
  name: Cosmic Media API
  slug: cosmicjs-com-media-api
- baseURL: https://api.cosmicjs.com/v3
  baseurl_source: declared
  description: Revisions are the version history of an Object. They can be created and read, but never edited or deleted.
  name: Cosmic Object revisions API
  slug: cosmicjs-com-object-revisions-api
- baseURL: https://api.cosmicjs.com/v3
  baseurl_source: declared
  description: 'Object types define the content model: the Metafields, localization settings, and display options shared by every Object in the type.'
  name: Cosmic Object types API
  slug: cosmicjs-com-object-types-api
- baseURL: https://api.cosmicjs.com/v3
  baseurl_source: declared
  description: Objects are the basic building blocks of content. Every Object belongs to an Object type and carries its field values under `metadata`.
  name: Cosmic Objects API
  slug: cosmicjs-com-objects-api
- baseURL: https://api.cosmicjs.com/v3
  baseurl_source: declared
  conformant_ops: 2
  description: Service health.
  name: Cosmic Status API
  slug: cosmicjs-com-status-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/cosmicjs-com/capabilities/cosmicjs-com-capability-edges.yml
  title: Cosmic Business Capability Map
  type: CapabilityMap
  url: capabilities/cosmicjs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cosmicjs-com/agentic-access/cosmicjs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cosmicjs-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cosmicjs-com/rate-limits/cosmicjs-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cosmicjs-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cosmicjs-com/plans/cosmicjs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cosmicjs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/rules/cosmicjs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cosmicjs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/json-ld/cosmicjs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cosmicjs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/vocabulary/cosmicjs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cosmicjs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cosmicjs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/data-model/cosmicjs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cosmicjs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/components/cosmicjs-com-components.yml
  title: ''
  type: Components
  url: components/cosmicjs-com-components.yml
- group: build
  href: https://artifacts.apis.io/cosmicjs-com/cli/cosmicjs-com-cli.yml
  title: ''
  type: CLI
  url: cli/cosmicjs-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/cosmicjs-com/changelog/cosmicjs-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cosmicjs-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/conventions/cosmicjs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cosmicjs-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cosmicjs.com/security
- group: operate
  href: https://artifacts.apis.io/cosmicjs-com/lifecycle/cosmicjs-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cosmicjs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/lifecycle/cosmicjs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cosmicjs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/errors/cosmicjs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cosmicjs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cosmicjs-com/conformance/cosmicjs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cosmicjs-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cosmicjs-com/overlays/cosmicjs-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cosmicjs-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cosmicjs-com/llms/cosmicjs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosmicjs-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cosmicjs-com/mcp/cosmicjs-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cosmicjs-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cosmicjs-com/mcp/cosmicjs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cosmicjs-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cosmicjs-com/well-known/cosmicjs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cosmicjs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cosmicjs-com/hosts/cosmicjs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosmicjs-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cosmicjs-com/integrations/cosmicjs-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cosmicjs-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cosmicjs-com/vendors/cosmicjs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosmicjs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cosmicjs-com/packages/cosmicjs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cosmicjs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cosmicjs-com/packages/cosmicjs-com-packages.yml
  title: ''
  type: Packages
  url: packages/cosmicjs-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs-v2.cosmicjs.com/dashboard/webhooks
- group: auth
  href: https://artifacts.apis.io/cosmicjs-com/authentication/cosmicjs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cosmicjs-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cosmicjs.com/
- group: auth
  href: https://artifacts.apis.io/cosmicjs-com/security/cosmicjs-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cosmicjs-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cosmicjs-com/security/cosmicjs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosmicjs-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.cosmicjs.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.cosmicjs.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cosmicjs.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.cosmicjs.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cosmicjs.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cosmicjs.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.cosmicjs.com/contact
- group: operate
  title: ''
  type: Community
  url: https://www.cosmicjs.com/community
- group: operate
  title: ''
  type: StatusPage
  url: https://cosmicstatus.com/
- group: auth
  title: ''
  type: Security
  url: https://www.cosmicjs.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cosmicjs
- group: start
  title: ''
  type: SignUp
  url: https://app.cosmicjs.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cosmicjs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cosmicjs.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/cosmicjs
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CosmicJS
- group: commercial
  href: https://artifacts.apis.io/cosmicjs-com/terms/cosmicjs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cosmicjs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cosmicjs-com/privacy/cosmicjs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cosmicjs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cosmicjs-com/eligibility/cosmicjs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cosmicjs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cosmicjs-com/ai-preferences/cosmicjs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cosmicjs-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cosmicjs-com/data-license/cosmicjs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cosmicjs-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cosmicjs/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cosmicjs/cosmic-agent-plugin
created: '2026-11-04'
description: Cosmic (cosmicjs.com) is an AI-native managed headless CMS for content teams. Editors publish without developer tickets while developers deliver content to any site, brand or locale through the Cosmic REST API, SDKs and CLI. The platform adds AI agents and workflows, an MCP server that gives AI clients CMS access, webhooks, a plugin and agent marketplace, and framework guides for Next.js, React, Astro, Nuxt, Vue, Svelte and Remix, with a free plan and paid tiers.
image: https://imgix.cosmicjs.com/e68365e0-5705-11f1-97f1-6d8ebd88a07e-og.png?w=1200&h=630&fit=crop&fm=jpg&q=80
json_schemas:
- name: BatchResponse
  property_count: 1
  slug: cosmicjs-com-batch-response
- name: BlocksResponse
  property_count: 1
  slug: cosmicjs-com-blocks-response
- name: MediaListResponse
  property_count: 3
  slug: cosmicjs-com-media-list-response
- name: MediaResponse
  property_count: 1
  slug: cosmicjs-com-media-response
- name: MediaUpdate
  property_count: 4
  slug: cosmicjs-com-media-update
- name: MessageResponse
  property_count: 1
  slug: cosmicjs-com-message-response
- name: ObjectCreate
  property_count: 11
  slug: cosmicjs-com-object-create
- name: ObjectTypeCreate
  property_count: 10
  slug: cosmicjs-com-object-type-create
- name: ObjectTypeUpdate
  property_count: 10
  slug: cosmicjs-com-object-type-update
- name: ObjectUpdate
  property_count: 10
  slug: cosmicjs-com-object-update
- name: RevisionCreate
  property_count: 10
  slug: cosmicjs-com-revision-create
- name: StatusResponse
  property_count: 2
  slug: cosmicjs-com-status-response
jsonld:
- class_count: 26
  name: Cosmicjs Com Context
  property_count: 62
  slug: cosmicjs-com-context
layout: provider
mcp_servers:
- description: 'Cosmic''s official MCP server (serverInfo cosmic-mcp 1.7.1). Hosted over streamable HTTP in two scopes — a bucket scope for content, media, object types and AI generation, and an agent scope for agent '
  name: Cosmic MCP Server
  slug: cosmic-mcp-server
modified: '2026-11-04'
name: Cosmic
nav: Providers
network: true
overview: 'Cosmic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Blocks API, Media API, Object revisions API, and 5 more. Tagged areas include Company, Headless CMS, Content Management, Content API, and AI Agents.


  The Cosmic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cosmic''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 49 more developer resources.'
plans:
- name: Cosmic Plans Pricing
  plan_count: 7
  slug: cosmicjs-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Cosmic Rate Limits
  slug: cosmicjs-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Cosmic API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: cosmicjs-com-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.63
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 85.7
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cosmic Authentication
  slug: cosmicjs-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cosmic Domain Security
  slug: cosmicjs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cosmic Trust Center
  slug: cosmicjs-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 4
skills:
- name: create-and-publish-content
  slug: cosmicjs-com-create-and-publish-content
  url: https://artifacts.apis.io/cosmicjs-com/skills/cosmicjs-com-create-and-publish-content.md
- name: evolve-content-model
  slug: cosmicjs-com-evolve-content-model
  url: https://artifacts.apis.io/cosmicjs-com/skills/cosmicjs-com-evolve-content-model.md
- name: manage-media
  slug: cosmicjs-com-manage-media
  url: https://artifacts.apis.io/cosmicjs-com/skills/cosmicjs-com-manage-media.md
- name: query-content
  slug: cosmicjs-com-query-content
  url: https://artifacts.apis.io/cosmicjs-com/skills/cosmicjs-com-query-content.md
slug: cosmicjs-com
tags:
- Company
- Headless CMS
- Content Management
- Content API
- AI Agents
- MCP
- Webhook
- JAMstack
website: https://www.cosmicjs.com/
---
