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
  - sandbox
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 5
  name: DokimiAI Agentic Access
  operation_count: 156
  slug: dokimiai-io-agentic-access
  summary_line: 156 operations · 85 acting · 5 human-in-the-loop
api_count: 4
apis:
- description: Remote, read-only MCP server (Claude connector) that lets a shop ask about its plan and trial, try-on products, try-on and add-to-cart statistics by SKU, and setup steps per sales channel. OAuth 2.1 w
  name: DokimiAI MCP Server
  slug: dokimiai-mcp
- description: 'Remote MCP server (Claude connector) for DokimiAI SNS: read scheduled social posts, campaigns, results, products and account state, and change post text, publish now, pause and resume posts. OAuth wit'
  name: DokimiAI SNS MCP Server
  slug: dokimiai-sns-mcp
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Admin API from DokimiAI, for admin.
  name: DokimiAI Admin API
  slug: dokimiai-io-admin-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Assets API from DokimiAI, for assets.
  name: DokimiAI Assets API
  slug: dokimiai-io-assets-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Auth API from DokimiAI, for auth.
  name: DokimiAI Auth API
  slug: dokimiai-io-auth-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Billing API from DokimiAI, for billing.
  name: DokimiAI Billing API
  slug: dokimiai-io-billing-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Checkout API from DokimiAI, for checkout.
  name: DokimiAI Checkout API
  slug: dokimiai-io-checkout-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Contact API from DokimiAI, for contact.
  name: DokimiAI Contact API
  slug: dokimiai-io-contact-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Dashboard API from DokimiAI, for dashboard.
  name: DokimiAI Dashboard API
  slug: dokimiai-io-dashboard-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Dl API from DokimiAI, for dl.
  name: DokimiAI Dl API
  slug: dokimiai-io-dl-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The DokimiAI Console API from DokimiAI, for dokimiai console.
  name: DokimiAI DokimiAI Console API
  slug: dokimiai-io-dokimiai-console-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Domains API from DokimiAI, for domains.
  name: DokimiAI Domains API
  slug: dokimiai-io-domains-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Embed API from DokimiAI, for embed.
  name: DokimiAI Embed API
  slug: dokimiai-io-embed-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The En API from DokimiAI, for en.
  name: DokimiAI En API
  slug: dokimiai-io-en-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Events API from DokimiAI, for events.
  name: DokimiAI Events API
  slug: dokimiai-io-events-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Go API from DokimiAI, for go.
  name: DokimiAI Go API
  slug: dokimiai-io-go-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Image Check API from DokimiAI, for image check.
  name: DokimiAI Image Check API
  slug: dokimiai-io-image-check-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Login API from DokimiAI, for login.
  name: DokimiAI Login API
  slug: dokimiai-io-login-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Partners API from DokimiAI, for partners.
  name: DokimiAI Partners API
  slug: dokimiai-io-partners-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Plan Features API from DokimiAI, for plan features.
  name: DokimiAI Plan Features API
  slug: dokimiai-io-plan-features-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Portal API from DokimiAI, for portal.
  name: DokimiAI Portal API
  slug: dokimiai-io-portal-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Products API from DokimiAI, for products.
  name: DokimiAI Products API
  slug: dokimiai-io-products-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Products.csv API from DokimiAI, for products.csv.
  name: DokimiAI Products.csv API
  slug: dokimiai-io-products-csv-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The R API from DokimiAI, for r.
  name: DokimiAI R API
  slug: dokimiai-io-r-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Report API from DokimiAI, for report.
  name: DokimiAI Report API
  slug: dokimiai-io-report-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Ses API from DokimiAI, for ses.
  name: DokimiAI Ses API
  slug: dokimiai-io-ses-api
- baseURL: https://console.dokimiai.io
  baseurl_source: declared
  description: The Settings API from DokimiAI, for settings.
  name: DokimiAI Settings API
  slug: dokimiai-io-settings-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Trial API from DokimiAI, for trial.
  name: DokimiAI Trial API
  slug: dokimiai-io-trial-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Unsubscribe API from DokimiAI, for unsubscribe.
  name: DokimiAI Unsubscribe API
  slug: dokimiai-io-unsubscribe-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Validate API from DokimiAI, for validate.
  name: DokimiAI Validate API
  slug: dokimiai-io-validate-api
- baseURL: https://api.dokimiai.io
  baseurl_source: declared
  description: The Webhook API from DokimiAI, for webhook.
  name: DokimiAI Webhook API
  slug: dokimiai-io-webhook-api
- baseURL: https://api.dokimiai.io/mcp
  baseurl_source: declared
  description: The Health API from DokimiAI, for health.
  name: DokimiAI Health API
  slug: dokimiai-io-health-api
artifact_total: 54
common:
- group: agent
  href: https://artifacts.apis.io/dokimiai-io/agentic-access/dokimiai-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dokimiai-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dokimiai-io/rate-limits/dokimiai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dokimiai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dokimiai-io/plans/dokimiai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dokimiai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/rules/dokimiai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/dokimiai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/json-ld/dokimiai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dokimiai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/dokimiai-io/vocabulary/dokimiai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dokimiai-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dokimiai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/data-model/dokimiai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dokimiai-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dokimiai-io/changelog/dokimiai-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dokimiai-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/conventions/dokimiai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dokimiai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dokimiai-io/authentication/dokimiai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dokimiai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dokimiai-io/scopes/dokimiai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dokimiai-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/lifecycle/dokimiai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dokimiai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/errors/dokimiai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dokimiai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dokimiai-io/conformance/dokimiai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dokimiai-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/dokimiai-io/overlays/dokimiai-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dokimiai-io-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/dokimiai-io/mcp/dokimiai-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dokimiai-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dokimiai-io/mcp/dokimiai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dokimiai-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dokimiai-io/well-known/dokimiai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dokimiai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dokimiai-io/hosts/dokimiai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dokimiai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dokimiai-io/integrations/dokimiai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dokimiai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dokimiai-io/vendors/dokimiai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dokimiai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dokimiai-io/packages/dokimiai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dokimiai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dokimiai-io/packages/dokimiai-io-packages.yml
  title: ''
  type: Packages
  url: packages/dokimiai-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://dokimiai.io/
- group: auth
  href: https://artifacts.apis.io/dokimiai-io/security/dokimiai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dokimiai-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dokimiai.io/install
- group: docs
  title: ''
  type: APIReference
  url: https://api.dokimiai.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dokimiai.io/install
- group: operate
  title: ''
  type: Support
  url: https://dokimiai.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://dokimiai.io/faq
- group: company
  title: ''
  type: Blog
  url: https://dokimiai.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://dokimiai.io/#pricing
- group: start
  title: ''
  type: Login
  url: https://console.dokimiai.io/login
- group: start
  title: ''
  type: SignUp
  url: https://dokimiai.io/trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dokimiai.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dokimiai.io/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://dokimiai.io/changelog/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dokimiai.io/en/legal/privacy
created: '2026-12-24'
description: DokimiAI is an AI virtual try-on SaaS for online stores, operated by WPKNET Inc. (株式会社ダブルピーケーネット, Tokyo). Shoppers try on earrings and hats in the browser with their camera, a photo or a stock avatar, and add the item straight to cart. It installs as a Shopify app, a WooCommerce plugin (WordPress.org and a full-feature ZIP), a PrestaShop module, or a script tag on any site. The company also runs DokimiAI SNS, which automates e-commerce social posting from mall campaign emails. Both products ship remote MCP servers listed as Claude connectors, protected by OAuth 2.1 with dynamic client registration.
image: https://dokimiai.io/ogp-1200x630.png
json_schemas:
- name: Body_admin_outreach_bulk_admin_outreach_bulk_post
  property_count: 17
  slug: dokimiai-io-body-admin-outreach-bulk-admin-outreach-bulk-post
- name: Body_admin_outreach_bulk_preview_admin_outreach_bulk_preview_post
  property_count: 16
  slug: dokimiai-io-body-admin-outreach-bulk-preview-admin-outreach-bulk-preview-post
- name: Body_admin_outreach_template_create_admin_outreach_templates_post
  property_count: 11
  slug: dokimiai-io-body-admin-outreach-template-create-admin-outreach-templates-post
- name: Body_admin_outreach_template_update_admin_outreach_templates__template_id__post
  property_count: 11
  slug: dokimiai-io-body-admin-outreach-template-update-admin-outreach-templates-template-id-post
- name: Body_admin_outreach_update_admin_outreach__contact_id__post
  property_count: 9
  slug: dokimiai-io-body-admin-outreach-update-admin-outreach-contact-id-post
- name: Body_auth_request_auth_request_post
  property_count: 5
  slug: dokimiai-io-body-auth-request-auth-request-post
- name: Body_billing_checkout_billing_checkout_post
  property_count: 4
  slug: dokimiai-io-body-billing-checkout-billing-checkout-post
- name: Body_partners_auth_request_partners_auth_request_post
  property_count: 6
  slug: dokimiai-io-body-partners-auth-request-partners-auth-request-post
- name: Body_partners_checkout_partners_checkout_post
  property_count: 5
  slug: dokimiai-io-body-partners-checkout-partners-checkout-post
- name: Body_partners_license_note_partners_licenses__key_id__note_post
  property_count: 5
  slug: dokimiai-io-body-partners-license-note-partners-licenses-key-id-note-post
- name: Body_partners_signup_partners_signup_post
  property_count: 8
  slug: dokimiai-io-body-partners-signup-partners-signup-post
- name: ContactIn
  property_count: 8
  slug: dokimiai-io-contact-in
jsonld:
- class_count: 58
  name: Dokimiai Io Context
  property_count: 81
  slug: dokimiai-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.dokimiai.io requiring OAuth; 4 tools listed.
  name: DokimiAI
  slug: dokimiai
modified: '2026-12-24'
name: DokimiAI
nav: Providers
network: true
overview: 'DokimiAI publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Admin API, Assets API, Auth API, and 29 more. Tagged areas include Virtual Try-On, E-Commerce, Shopify, WooCommerce, and PrestaShop.


  The DokimiAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DokimiAI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, FAQ, and 32 more developer resources.'
plans:
- name: DokimiAI Plans Pricing
  plan_count: 3
  slug: dokimiai-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: DokimiAI Rate Limits
  slug: dokimiai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: DokimiAI API Rules
  rule_count: 37
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 4
  slug: dokimiai-io-rules
scopes:
- name: DokimiAI Scopes
  scope_count: 3
  slug: dokimiai-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.9
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 55.2
    discoverability: 73.3
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.7
      derived: 2
      marker_coverage: 100.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: DokimiAI Authentication
  slug: dokimiai-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DokimiAI Domain Security
  slug: dokimiai-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: embed-try-on-widget
  slug: dokimiai-io-embed-try-on-widget
  url: https://artifacts.apis.io/dokimiai-io/skills/dokimiai-io-embed-try-on-widget.md
slug: dokimiai-io
tags:
- Virtual Try-On
- E-Commerce
- Shopify
- WooCommerce
- PrestaShop
- Software-as-a-Service
website: https://dokimiai.io/
---
