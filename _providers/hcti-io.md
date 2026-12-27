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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: HTML/CSS to Image Agentic Access
  operation_count: 65
  slug: hcti-io-agentic-access
  summary_line: 65 operations · 37 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets AI assistants render HTML/CSS and screenshots, create recordings, manage templates, assets, proxies, storage destinations, OG configs and webhooks, and c
  name: HTML/CSS to Image MCP Server
  slug: html-css-to-image-mcp-server
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The API Keys API from HTML/CSS to Image, for api keys.
  name: HTML/CSS to Image API Keys API
  slug: hcti-io-api-keys-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Asset Library API from HTML/CSS to Image, for asset library.
  name: HTML/CSS to Image Asset Library API
  slug: hcti-io-asset-library-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The feedback API from HTML/CSS to Image, for feedback.
  name: HTML/CSS to Image Feedback API
  slug: hcti-io-feedback-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Images API from HTML/CSS to Image, for images.
  name: HTML/CSS to Image Images API
  slug: hcti-io-images-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The OG Configs API from HTML/CSS to Image, for og configs.
  name: HTML/CSS to Image OG Configs API
  slug: hcti-io-og-configs-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Proxies API from HTML/CSS to Image, for proxies.
  name: HTML/CSS to Image Proxies API
  slug: hcti-io-proxies-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Recordings API from HTML/CSS to Image, for recordings.
  name: HTML/CSS to Image Recordings API
  slug: hcti-io-recordings-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Storage Destinations API from HTML/CSS to Image, for storage destinations.
  name: HTML/CSS to Image Storage Destinations API
  slug: hcti-io-storage-destinations-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Templates API from HTML/CSS to Image, for templates.
  name: HTML/CSS to Image Templates API
  slug: hcti-io-templates-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Usage API from HTML/CSS to Image, for usage.
  name: HTML/CSS to Image Usage API
  slug: hcti-io-usage-api
- baseURL: https://hcti.io
  baseurl_source: declared
  description: The Webhooks API from HTML/CSS to Image, for webhooks.
  name: HTML/CSS to Image Webhooks API
  slug: hcti-io-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Hcti Io Webhooks
  slug: hcti-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/hcti-io/agentic-access/hcti-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hcti-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hcti-io/rate-limits/hcti-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hcti-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hcti-io/plans/hcti-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hcti-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/rules/hcti-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hcti-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/json-ld/hcti-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hcti-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hcti-io/vocabulary/hcti-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hcti-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hcti-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/asyncapi/hcti-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hcti-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/data-model/hcti-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hcti-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hcti-io/changelog/hcti-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hcti-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/conventions/hcti-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hcti-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hcti-io/security/hcti-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hcti-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hcti-io/scopes/hcti-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hcti-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/lifecycle/hcti-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hcti-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/errors/hcti-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hcti-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hcti-io/conformance/hcti-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hcti-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hcti-io/llms/hcti-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hcti-io-llms.txt
- group: build
  href: https://artifacts.apis.io/hcti-io/mcp/hcti-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hcti-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hcti-io/mcp/hcti-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hcti-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hcti-io/well-known/hcti-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hcti-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hcti-io/hosts/hcti-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hcti-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hcti-io/integrations/hcti-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hcti-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hcti-io/vendors/hcti-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hcti-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hcti-io/packages/hcti-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hcti-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hcti-io/packages/hcti-io-packages.yml
  title: ''
  type: Packages
  url: packages/hcti-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.htmlcsstoimage.com
- group: auth
  title: ''
  type: Security
  url: https://htmlcsstoimage.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://htmlcsstoimage.com/templates/playground
- group: auth
  href: https://artifacts.apis.io/hcti-io/authentication/hcti-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hcti-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hcti-io/security/hcti-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hcti-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htmlcsstoimage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.htmlcsstoimage.com
- group: docs
  title: ''
  type: APIReference
  url: https://htmlcsstoimage.com/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.htmlcsstoimage.com/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://htmlcsstoimage.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.htmlcsstoimage.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/htmlcsstoimage
- group: start
  title: ''
  type: Login
  url: https://htmlcsstoimage.com/account/login
- group: start
  title: ''
  type: SignUp
  url: https://htmlcsstoimage.com/join
- group: build
  title: ''
  type: Postman
  url: https://docs.htmlcsstoimage.com/guides/workflows/postman/
- group: commercial
  title: ''
  type: Pricing
  url: https://htmlcsstoimage.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htmlcsstoimage.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://htmlcsstoimage.com/terms
- group: build
  title: ''
  type: Integrations
  url: https://docs.htmlcsstoimage.com/integrations/
- group: other
  title: ''
  type: Subprocessors
  url: https://htmlcsstoimage.com/third-party-providers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://htmlcsstoimage.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://htmlcsstoimage.com/dpa
- group: operate
  title: ''
  type: Support
  url: mailto:support@htmlcsstoimage.com
- group: operate
  title: ''
  type: FAQ
  url: https://docs.htmlcsstoimage.com/faq/
created: '2026-12-25'
description: HTML/CSS to Image (HCTI), operated by Code Happy, LLC, is a rendering API that turns HTML and CSS, saved templates or any public URL into PNG, JPG, WebP and PDF images, website screenshots, and MP4, WebM or GIF screen recordings using headless Chrome. It adds a Management API for API keys, proxies, S3-compatible storage destinations, Open Graph image configurations, an asset library, usage and signed webhooks, a remote OAuth MCP server at mcp.hcti.io for AI assistants, official client libraries, Terraform and Pulumi providers, and no-code integrations with Zapier, Make, n8n, Pipedream and Power Automate.
image: https://hcti.io/v1/image/t-9f6526a7-aa2c-4fbb-8723-06eff1c60e89/86470daaa27d2d7c7525e7a480c93aa903b9a6aaca411e88553a2d26821f7ed0?title=HTML%2FCSS%20to%20Image%20API
json_schemas:
- name: ApiKeyWithSecret
  property_count: 10
  slug: hcti-io-api-key-with-secret
- name: CreateOrUpdateApiKeyRequest
  property_count: 5
  slug: hcti-io-create-or-update-api-key-request
- name: CreateOrUpdateWebhookRequest
  property_count: 6
  slug: hcti-io-create-or-update-webhook-request
- name: HTML/CSS Image Request
  property_count: 28
  slug: hcti-io-image-request-image-request-html-css
- name: Template Request
  property_count: 26
  slug: hcti-io-template-request
- name: Webhook
  property_count: 12
  slug: hcti-io-webhook
jsonld:
- class_count: 120
  name: Hcti Io Context
  property_count: 202
  slug: hcti-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hcti.io over streamable HTTP requiring OAuth; 48 tools listed.
  name: HTML/CSS to Image MCP Server
  slug: html-css-to-image-mcp-server
modified: '2026-12-25'
name: HTML/CSS to Image
nav: Providers
network: true
overview: 'HTML/CSS to Image publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Keys API, Asset Library API, Feedback API, and 9 more. Tagged areas include Company, HTML to Image, Screenshots, PDF Generation, and Image Generation.


  The HTML/CSS to Image catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HTML/CSS to Image''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: HTML/CSS to Image Plans Pricing
  plan_count: 12
  slug: hcti-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 16
  name: HTML/CSS to Image Rate Limits
  slug: hcti-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: HTML/CSS to Image API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 8
  slug: hcti-io-rules
scopes:
- name: HTML/CSS to Image Scopes
  scope_count: 26
  slug: hcti-io-scopes
  summary_line: 26 scopes
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.85
      facet: regulatory
      mean: 17.9
      score: 50.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.27
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 84.2
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 50.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HTML/CSS to Image Authentication
  slug: hcti-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: HTML/CSS to Image Domain Security
  slug: hcti-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: HTML/CSS to Image Vulnerability Disclosure
  slug: hcti-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: manage-webhooks
  slug: hcti-io-manage-webhooks
  url: https://artifacts.apis.io/hcti-io/skills/hcti-io-manage-webhooks.md
- name: record-page-video
  slug: hcti-io-record-page-video
  url: https://artifacts.apis.io/hcti-io/skills/hcti-io-record-page-video.md
- name: render-html-to-image
  slug: hcti-io-render-html-to-image
  url: https://artifacts.apis.io/hcti-io/skills/hcti-io-render-html-to-image.md
slug: hcti-io
tags:
- Company
- HTML to Image
- Screenshots
- PDF Generation
- Image Generation
- Open Graph Images
- Screen Recording
- MCP
- Webhook
- Templates
website: https://htmlcsstoimage.com/
---
