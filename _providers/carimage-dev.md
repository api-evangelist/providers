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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Car Image API Agentic Access
  operation_count: 92
  slug: carimage-dev-agentic-access
  summary_line: 92 operations · 44 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: 'Textured GLB, USDZ and FBX models of any catalog vehicle in any paint. Beta: $5.00 per vehicle and color, paid upfront in Stripe Checkout (credits do not buy one); free to poll and download.'
  name: Car Image API 3D models API
  slug: carimage-dev-3d-models-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Balance and usage.
  name: Car Image API Account API
  slug: carimage-dev-account-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: 'Endpoints built for AI agents: MCP and telemetry.'
  name: Car Image API Agents API
  slug: carimage-dev-agents-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: RFC 8628-style device login used by `npx @meterapp/car-image login`.
  name: Car Image API Auth API
  slug: carimage-dev-auth-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Hosted Stripe pages for plans (and Image Packs from the dashboard). Credits are not sold. Nothing is charged by the API itself; a human completes every payment.
  name: Car Image API Billing API
  slug: carimage-dev-billing-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Public vehicle catalog (no key required), and the keyed check of a whole list of vehicles.
  name: Car Image API Catalog API
  slug: carimage-dev-catalog-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: 'The public feedback board: feature requests, vehicle requests and issue reports (private to the reporter until published), upvotes, comments, official responses and status changes, each one emailed to'
  name: Car Image API Feedback API
  slug: carimage-dev-feedback-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: 'One-time Image Packs and Vehicle Packs: buy a number of units (one vehicle view each, or one vehicle in every view) at any quantity from 20, make them in batches over 180 days at the highest quality w'
  name: Car Image API Image Packs API
  slug: carimage-dev-image-packs-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Billed image delivery and free discovery helpers.
  name: Car Image API Images API
  slug: carimage-dev-images-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: /images/car.png embed endpoint with partner signatures.
  name: Car Image API Legacy API
  slug: carimage-dev-legacy-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Which views of a vehicle are stored, at which quality and paint version (free), and on-demand upgrades that redraw a stored view with the latest paint version at enhanced quality (20 credits, refunded
  name: Car Image API Quality API
  slug: carimage-dev-quality-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Public reviews of Car Image with the team's responses. One per account; free.
  name: Car Image API Reviews API
  slug: carimage-dev-reviews-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: 'Browser-safe delivery URLs: billed once at creation, free to load until expiry.'
  name: Car Image API Signed URLs API
  slug: carimage-dev-signed-urls-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: Free VIN decoding backed by NHTSA vPIC; names the catalog vehicle a VIN maps to.
  name: Car Image API VIN API
  slug: carimage-dev-vin-api
- baseURL: https://carimage.dev
  baseurl_source: declared
  description: 'Account webhook endpoints that receive signed events about the images and models the account uses, their deliveries, and the same events to poll for 30 days. Free; events beyond `webhook.test` need a '
  name: Car Image API Webhooks API
  slug: carimage-dev-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Carimage Dev Webhooks
  slug: carimage-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/carimage-dev/agentic-access/carimage-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carimage-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/carimage-dev/rate-limits/carimage-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carimage-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carimage-dev/plans/carimage-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carimage-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/rules/carimage-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/carimage-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/json-ld/carimage-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carimage-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/carimage-dev/vocabulary/carimage-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carimage-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/carimage-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/asyncapi/carimage-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/carimage-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/data-model/carimage-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carimage-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/carimage-dev/cli/carimage-dev-cli.yml
  title: ''
  type: CLI
  url: cli/carimage-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/carimage-dev/changelog/carimage-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carimage-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/conventions/carimage-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/carimage-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/conventions/carimage-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carimage-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/carimage-dev/scopes/carimage-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/carimage-dev-scopes.yml
- group: operate
  href: https://artifacts.apis.io/carimage-dev/lifecycle/carimage-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/carimage-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/lifecycle/carimage-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carimage-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/errors/carimage-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/carimage-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/errors/carimage-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carimage-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carimage-dev/conformance/carimage-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carimage-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/carimage-dev/overlays/carimage-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/carimage-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/carimage-dev/llms/carimage-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carimage-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/carimage-dev/mcp/carimage-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/carimage-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/carimage-dev/mcp/carimage-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/carimage-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/carimage-dev/well-known/carimage-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carimage-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/carimage-dev/hosts/carimage-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/carimage-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/carimage-dev/integrations/carimage-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/carimage-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/carimage-dev/vendors/carimage-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/carimage-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/carimage-dev/packages/carimage-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/carimage-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/carimage-dev/packages/carimage-dev-packages.yml
  title: ''
  type: Packages
  url: packages/carimage-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/carimage-dev/authentication/carimage-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carimage-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carimage-dev/security/carimage-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carimage-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carimage.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://carimage.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://carimage.dev/docs
- group: auth
  title: ''
  type: Authentication
  url: https://carimage.dev/docs/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://carimage.dev/docs/rate-limits
- group: design
  title: ''
  type: Errors
  url: https://carimage.dev/docs/errors
- group: operate
  title: ''
  type: ChangeLog
  url: https://carimage.dev/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://carimage.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://carimage.dev/login
- group: start
  title: ''
  type: Login
  url: https://carimage.dev/login
- group: start
  title: ''
  type: Sandbox
  url: https://carimage.dev/playground
- group: operate
  title: ''
  type: StatusPage
  url: https://carimage.dev/status
- group: operate
  title: ''
  type: Support
  url: https://carimage.dev/help
- group: other
  title: ''
  type: Email
  url: mailto:support@carimage.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carimage.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carimage.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MeterApp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://carimage.dev/llms.txt
created: '2026-12-24'
description: Car Image API, operated by Meter App Inc. (a Delaware corporation, branded Meter), is a vehicle image API that serves studio-quality, transparent-background car images for marketplaces, dealer software, wrap/tint/PPF visualizers, rental, leasing, insurance and auction tools. Developers request any vehicle in Meter's open vehicle-db catalog by id, VIN or make/model/year, from multiple angles, in any paint color and any size, via a REST API, signed image URLs, a CLI (npx @meterapp/car-image) and a remote MCP server, with free, monthly and enterprise plans.
image: https://carimage.dev/opengraph-image
json_schemas:
- name: AccountResponse
  property_count: 3
  slug: carimage-dev-account-response
- name: ImageLandmarksResponse
  property_count: 2
  slug: carimage-dev-image-landmarks-response
- name: ImageOptionsResponse
  property_count: 2
  slug: carimage-dev-image-options-response
- name: ImageReport
  property_count: 18
  slug: carimage-dev-image-report
- name: ImageRequest
  property_count: 22
  slug: carimage-dev-image-request
- name: VehicleCheckResponse
  property_count: 2
  slug: carimage-dev-vehicle-check-response
jsonld:
- class_count: 115
  name: Carimage Dev Context
  property_count: 321
  slug: carimage-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at carimage.dev requiring OAuth.
  name: Car Image API MCP servers
  slug: car-image-api-mcp-servers
modified: '2026-12-24'
name: Car Image API
nav: Providers
network: true
overview: 'Car Image API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including 3D models API, Account API, Agents API, and 12 more. Tagged areas include Company, Automotive, Vehicle Images, Image, and Car Data.


  The Car Image API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Car Image API''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Car Image API Plans Pricing
  plan_count: 5
  slug: carimage-dev-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 9
  name: Car Image API Rate Limits
  slug: carimage-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Car Image API API Rules
  rule_count: 68
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 15
  slug: carimage-dev-rules
scopes:
- name: Car Image API Scopes
  scope_count: 4
  slug: carimage-dev-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 67.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 84.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Car Image API Authentication
  slug: carimage-dev-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Car Image API Domain Security
  slug: carimage-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: carimage-dev-3d-model
  slug: carimage-dev-3d-model
  url: https://artifacts.apis.io/carimage-dev/skills/carimage-dev-3d-model.md
- name: carimage-dev-decode-vin
  slug: carimage-dev-decode-vin
  url: https://artifacts.apis.io/carimage-dev/skills/carimage-dev-decode-vin.md
- name: carimage-dev-render-vehicle-image
  slug: carimage-dev-render-vehicle-image
  url: https://artifacts.apis.io/carimage-dev/skills/carimage-dev-render-vehicle-image.md
- name: carimage-dev-signed-image-urls
  slug: carimage-dev-signed-image-urls
  url: https://artifacts.apis.io/carimage-dev/skills/carimage-dev-signed-image-urls.md
- name: carimage-dev-webhooks
  slug: carimage-dev-webhooks
  url: https://artifacts.apis.io/carimage-dev/skills/carimage-dev-webhooks.md
slug: carimage-dev
tags:
- Company
- Automotive
- Vehicle Images
- Image
- Car Data
- VIN Decoding
- Dealers
- Marketplace
- MCP
website: https://carimage.dev/
---
