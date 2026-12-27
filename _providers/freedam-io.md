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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 4
  name: Freedam Agentic Access
  operation_count: 57
  slug: freedam-io-agentic-access
  summary_line: 57 operations · 28 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server built into Freedam that lets Claude, ChatGPT and other MCP clients search approved assets, check usage rights and brand compliance, edit metadata, manage collectio
  name: Freedam MCP Server
  slug: freedam-mcp-server
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Asset API from Freedam, for asset.
  name: Freedam Asset API
  slug: freedam-io-asset-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The AssetEmbed API from Freedam, for assetembed.
  name: Freedam Asset Embed API
  slug: freedam-io-assetembed-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Collection API from Freedam, for collection.
  name: Freedam Collection API
  slug: freedam-io-collection-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Consent API from Freedam, for consent.
  name: Freedam Consent API
  slug: freedam-io-consent-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Metadata API from Freedam, for metadata.
  name: Freedam Metadata API
  slug: freedam-io-metadata-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Operation API from Freedam, for operation.
  name: Freedam Operation API
  slug: freedam-io-operation-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Publication API from Freedam, for publication.
  name: Freedam Publication API
  slug: freedam-io-publication-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Share API from Freedam, for share.
  name: Freedam Share API
  slug: freedam-io-share-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Suggestion API from Freedam, for suggestion.
  name: Freedam Suggestion API
  slug: freedam-io-suggestion-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Upload API from Freedam, for upload.
  name: Freedam Upload API
  slug: freedam-io-upload-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Usage API from Freedam, for usage.
  name: Freedam Usage API
  slug: freedam-io-usage-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The User API from Freedam, for user.
  name: Freedam User API
  slug: freedam-io-user-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The Webhook API from Freedam, for webhook.
  name: Freedam Webhook API
  slug: freedam-io-webhook-api
- baseURL: https://freedam.io/api/v1
  baseurl_source: declared
  description: The API Token API from Freedam, for api token.
  name: Freedam API Token API
  slug: freedam-io-api-token-api
artifact_total: 35
asyncapis:
- description: ''
  name: Freedam Io Webhooks
  slug: freedam-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/freedam-io/agentic-access/freedam-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freedam-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/freedam-io/rate-limits/freedam-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freedam-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freedam-io/plans/freedam-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freedam-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/rules/freedam-io-rules.yml
  title: ''
  type: Spectral
  url: rules/freedam-io-rules.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/json-ld/freedam-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freedam-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/freedam-io/vocabulary/freedam-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freedam-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/freedam-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/asyncapi/freedam-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/freedam-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/data-model/freedam-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freedam-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/components/freedam-io-components.yml
  title: ''
  type: Components
  url: components/freedam-io-components.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/conventions/freedam-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/freedam-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/conventions/freedam-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freedam-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/freedam-io/scopes/freedam-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/freedam-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/lifecycle/freedam-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freedam-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/errors/freedam-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/freedam-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/errors/freedam-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freedam-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freedam-io/conformance/freedam-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freedam-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freedam-io/llms/freedam-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freedam-io-llms.txt
- group: build
  href: https://artifacts.apis.io/freedam-io/mcp/freedam-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/freedam-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/freedam-io/mcp/freedam-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freedam-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freedam-io/well-known/freedam-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freedam-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/freedam-io/hosts/freedam-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/freedam-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/freedam-io/integrations/freedam-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/freedam-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/freedam-io/vendors/freedam-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/freedam-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/freedam-io/packages/freedam-io-packages.yml
  title: ''
  type: Packages
  url: packages/freedam-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@freedam/sdk
- group: auth
  href: https://artifacts.apis.io/freedam-io/authentication/freedam-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freedam-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freedam-io/security/freedam-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freedam-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freedam.io/
- group: other
  title: ''
  type: AITransparency
  url: https://freedam.io/guide/eu-ai-act-ai-content-labelling
- group: other
  title: ''
  type: DataResidency
  url: https://freedam.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://freedam.io/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://freedam.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://freedam.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://freedam.io/dam-setup
- group: start
  title: ''
  type: SignUp
  url: https://freedam.io/subscribe
- group: start
  title: ''
  type: Login
  url: https://freedam.io/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://freedam.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freedam.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freedam.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://freedam.io/security
- group: build
  title: ''
  type: Integrations
  url: https://freedam.io/integrations
- group: operate
  title: ''
  type: Contact
  url: https://freedam.io/contact
- group: company
  title: ''
  type: Blog
  url: https://freedam.io/engineering
created: '2026-12-25'
description: Freedam is proprietary digital asset management (DAM) software, offered as a hosted service with workspaces hosted in Germany or as a self-hosted license, providing one library for brand assets with AI tagging, semantic and visual search, usage-rights tracking, C2PA Content Credentials checks and brand portals. Developers integrate through a versioned REST API with scoped tokens and an OpenAPI 3.1 reference, signed webhooks, the official @freedam/sdk TypeScript client, the @freedam/picker embeddable asset picker, and a remote MCP server that lets Claude, ChatGPT and other AI assistants search, organize, upload and share assets with the signed-in user's permissions.
image: https://freedam.io/images/og/default.png
json_schemas:
- name: AssetResource
  property_count: 56
  slug: freedam-io-asset-resource
- name: CreateShareRequest
  property_count: 14
  slug: freedam-io-create-share-request
- name: CreateUploadBatchRequest
  property_count: 11
  slug: freedam-io-create-upload-batch-request
- name: PublicationResource
  property_count: 24
  slug: freedam-io-publication-resource
- name: ReviewSuggestionsRequest
  property_count: 1
  slug: freedam-io-review-suggestions-request
- name: UploadFileRequest
  property_count: 10
  slug: freedam-io-upload-file-request
jsonld:
- class_count: 32
  name: Freedam Io Context
  property_count: 185
  slug: freedam-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at freedam.io requiring OAuth; 34 tools listed.
  name: Freedam MCP server
  slug: freedam-mcp-server
modified: '2026-12-25'
name: Freedam
nav: Providers
network: true
overview: 'Freedam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Asset API, Asset Embed API, Collection API, and 12 more. Tagged areas include Company, Digital Asset Management, Brand Management, Media Management, and MCP.


  The Freedam catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Freedam''s developer surface includes authentication, documentation, getting-started guide, signup flow, pricing, engineering blog, and 38 more developer resources.'
plans:
- name: Freedam Plans Pricing
  plan_count: 4
  slug: freedam-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Freedam Rate Limits
  slug: freedam-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Freedam API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 7
  slug: freedam-io-rules
scopes:
- name: Freedam Scopes
  scope_count: 22
  slug: freedam-io-scopes
  summary_line: 22 scopes
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 15.1
      score: 43.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.12
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Freedam Authentication
  slug: freedam-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Freedam Domain Security
  slug: freedam-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bulk-update-metadata
  slug: freedam-io-bulk-update-metadata
  url: https://artifacts.apis.io/freedam-io/skills/freedam-io-bulk-update-metadata.md
- name: manage-webhooks
  slug: freedam-io-manage-webhooks
  url: https://artifacts.apis.io/freedam-io/skills/freedam-io-manage-webhooks.md
- name: search-and-share-assets
  slug: freedam-io-search-and-share-assets
  url: https://artifacts.apis.io/freedam-io/skills/freedam-io-search-and-share-assets.md
- name: upload-assets
  slug: freedam-io-upload-assets
  url: https://artifacts.apis.io/freedam-io/skills/freedam-io-upload-assets.md
slug: freedam-io
tags:
- Company
- Digital Asset Management
- Brand Management
- Media Management
- MCP
- Webhook
- Content Credentials
website: https://freedam.io/
---
