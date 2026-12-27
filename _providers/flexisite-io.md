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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: FlexiSite.io Agentic Access
  operation_count: 32
  slug: flexisite-io-agentic-access
  summary_line: 32 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for building and launching business websites, payment setup, daily business operations and local commerce, with focused build, ops and commerce suites and an npm stdi
  name: FlexiSite.io MCP Server
  slug: mcp-server
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Blocks API from FlexiSite.io, for blocks.
  name: FlexiSite.io Blocks API
  slug: flexisite-io-blocks-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Commerce API from FlexiSite.io, for commerce.
  name: FlexiSite.io Commerce API
  slug: flexisite-io-commerce-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Drafts API from FlexiSite.io, for drafts.
  name: FlexiSite.io Drafts API
  slug: flexisite-io-drafts-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Facts API from FlexiSite.io, for facts.
  name: FlexiSite.io Facts API
  slug: flexisite-io-facts-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Me API from FlexiSite.io, for me.
  name: FlexiSite.io Me API
  slug: flexisite-io-me-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Media API from FlexiSite.io, for media.
  name: FlexiSite.io Media API
  slug: flexisite-io-media-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Quick Build API from FlexiSite.io, for quick build.
  name: FlexiSite.io Quick Build API
  slug: flexisite-io-quick-build-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Subdomains API from FlexiSite.io, for subdomains.
  name: FlexiSite.io Subdomains API
  slug: flexisite-io-subdomains-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Templates API from FlexiSite.io, for templates.
  name: FlexiSite.io Templates API
  slug: flexisite-io-templates-api
- baseURL: https://flexisite.io/api/agent/v1
  baseurl_source: declared
  description: The Validate API from FlexiSite.io, for validate.
  name: FlexiSite.io Validate API
  slug: flexisite-io-validate-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/flexisite-io/agentic-access/flexisite-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexisite-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flexisite-io/plans/flexisite-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexisite-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/rules/flexisite-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flexisite-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/json-ld/flexisite-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flexisite-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flexisite-io/vocabulary/flexisite-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flexisite-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flexisite-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/data-model/flexisite-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexisite-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/conventions/flexisite-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flexisite-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/conventions/flexisite-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flexisite-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/lifecycle/flexisite-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flexisite-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/errors/flexisite-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexisite-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/errors/flexisite-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexisite-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flexisite-io/conformance/flexisite-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexisite-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexisite-io/llms/flexisite-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexisite-io-llms.txt
- group: other
  href: https://artifacts.apis.io/flexisite-io/a2a/flexisite-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flexisite-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/flexisite-io/mcp/flexisite-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/flexisite-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flexisite-io/well-known/flexisite-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexisite-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flexisite-io/hosts/flexisite-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flexisite-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flexisite-io/integrations/flexisite-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flexisite-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flexisite-io/vendors/flexisite-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flexisite-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flexisite-io/packages/flexisite-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flexisite-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flexisite-io/packages/flexisite-io-packages.yml
  title: ''
  type: Packages
  url: packages/flexisite-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.flexisite.io/
- group: company
  title: ''
  type: Website
  url: https://flexisite.io/
- group: docs
  title: ''
  type: Documentation
  url: https://flexisite.io/build-with-ai
- group: docs
  title: ''
  type: Documentation
  url: https://flexisite-io.gitbook.io/flexisite.io-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flexisite-io.gitbook.io/flexisite.io-docs/mcp-technical-quickstart-claude-and-cursor
- group: commercial
  title: ''
  type: Pricing
  url: https://flexisite.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.flexisite.io/
- group: company
  title: ''
  type: BlogRSS
  url: https://flexisite.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexisite-io
- group: start
  title: ''
  type: SignUp
  url: https://flexisite.io/register
- group: start
  title: ''
  type: Login
  url: https://flexisite.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexisite.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexisite.io/privacy
- group: company
  title: ''
  type: About
  url: https://flexisite.io/about
- group: company
  title: ''
  type: Partners
  url: https://partners.flexisite.io/
- group: auth
  href: https://artifacts.apis.io/flexisite-io/scopes/flexisite-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flexisite-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/flexisite-io/authentication/flexisite-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexisite-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flexisite-io/security/flexisite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexisite-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flexisite.io/privacy
created: '2026-12-25'
description: FlexiSite.io, published by FlexiSite Inc., is a free all-in-one website builder and business platform for small businesses, instructors, studios, court venues and shops, combining hosted websites, class and appointment booking, an online shop, a client CRM and Stripe or bank-transfer payments. It exposes an agent-ready OpenAPI 3.1 REST API and a remote MCP server so AI assistants can build and hand over sites without a login, discover live businesses, check availability, quote and generate verified Stripe Checkout links, and, with OAuth 2.1, run an owner's daily orders, bookings and inquiries.
image: https://flexisite.io/api/og?title=Your%20business%20website%2C%20live%20in%202%20minutes
json_schemas:
- name: ConfigureStoreSettingsBody
  property_count: 15
  slug: flexisite-io-configure-store-settings-body
- name: CreateBookingCheckoutBody
  property_count: 0
  slug: flexisite-io-create-booking-checkout-body
- name: EditBody
  property_count: 2
  slug: flexisite-io-edit-body
- name: OwnerOpsBody
  property_count: 2
  slug: flexisite-io-owner-ops-body
- name: QuickBuildBody
  property_count: 0
  slug: flexisite-io-quick-build-body
- name: SiteSpec
  property_count: 9
  slug: flexisite-io-site-spec
jsonld:
- class_count: 14
  name: Flexisite Io Context
  property_count: 67
  slug: flexisite-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at flexisite.io; 41 tools listed.
  name: FlexiSite.io MCP server
  slug: flexisite-mcp
modified: '2026-12-25'
name: FlexiSite.io
nav: Providers
network: true
overview: 'FlexiSite.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Blocks API, Commerce API, Drafts API, and 8 more. Tagged areas include Company, Website Builder, Booking, E-Commerce, and Payments.


  The FlexiSite.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlexiSite.io''s developer surface includes documentation, getting-started guide, pricing, engineering blog, signup flow, authentication, and 35 more developer resources.'
plans:
- name: FlexiSite.io Plans Pricing
  plan_count: 2
  slug: flexisite-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: FlexiSite.io Rate Limits
  slug: flexisite-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: FlexiSite.io API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 3
  slug: flexisite-io-rules
scopes:
- name: FlexiSite.io Scopes
  scope_count: 6
  slug: flexisite-io-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.4
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FlexiSite.io Authentication
  slug: flexisite-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FlexiSite.io Domain Security
  slug: flexisite-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: build-business-website
  slug: flexisite-io-build-business-website
  url: https://artifacts.apis.io/flexisite-io/skills/flexisite-io-build-business-website.md
- name: manage-daily-ops
  slug: flexisite-io-manage-daily-ops
  url: https://artifacts.apis.io/flexisite-io/skills/flexisite-io-manage-daily-ops.md
- name: shop-and-book
  slug: flexisite-io-shop-and-book
  url: https://artifacts.apis.io/flexisite-io/skills/flexisite-io-shop-and-book.md
slug: flexisite-io
tags:
- Company
- Website Builder
- Booking
- E-Commerce
- Payments
- MCP
- Small Business
- AI Agents
website: https://flexisite.io/
---
