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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.brandextractor.io/api/v1
  baseurl_source: declared
  description: REST API that extracts complete brand context from a domain (visual identity, business identity, market fit, audience, tone and voice, ad examples, positioning, technical, SEO and compliance sections)
  name: Brand Extractor API
  slug: brand-extractor-api
- description: Remote streamable-HTTP MCP server, protected by OAuth or a Bearer API key, that exposes cached brand context, brand voice, positioning and colors, explicit fresh extraction, ad copy creation, saved br
  name: Brand Extractor MCP Server
  slug: brand-extractor-mcp
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/brandextractor-io/rate-limits/brandextractor-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandextractor-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandextractor-io/plans/brandextractor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandextractor-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/rules/brandextractor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/brandextractor-io-rules.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/json-ld/brandextractor-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brandextractor-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/brandextractor-io/vocabulary/brandextractor-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brandextractor-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/brandextractor-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/data-model/brandextractor-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brandextractor-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/brandextractor-io/changelog/brandextractor-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brandextractor-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/conventions/brandextractor-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandextractor-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brandextractor-io/authentication/brandextractor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandextractor-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandextractor-io/scopes/brandextractor-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandextractor-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/lifecycle/brandextractor-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandextractor-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/errors/brandextractor-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandextractor-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/brandextractor-io/conformance/brandextractor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandextractor-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/brandextractor-io/overlays/brandextractor-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandextractor-io-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/brandextractor-io/mcp/brandextractor-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/brandextractor-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/brandextractor-io/mcp/brandextractor-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandextractor-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandextractor-io/well-known/brandextractor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandextractor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/brandextractor-io/hosts/brandextractor-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandextractor-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brandextractor-io/integrations/brandextractor-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brandextractor-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brandextractor-io/vendors/brandextractor-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandextractor-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.brandextractor.io/blog/agency-client-onboarding-brand-context/
- group: company
  title: ''
  type: Website
  url: https://www.brandextractor.io/
- group: auth
  href: https://artifacts.apis.io/brandextractor-io/security/brandextractor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandextractor-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.brandextractor.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.brandextractor.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brandextractor.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.brandextractor.io/blog/
- group: start
  title: ''
  type: Login
  url: https://app.brandextractor.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.brandextractor.io/login?intent=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandextractor.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandextractor.io/legal/privacy/
- group: company
  title: ''
  type: About
  url: https://www.brandextractor.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.brandextractor.io/legal/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.brandextractor.io/api/mcp
  - status: 200
    url: https://brandextractor.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Brand Extractor, built by Emil Franzen at Searchbase, turns publicly observable website signals into structured brand context (visual identity, colors, typography, business identity, positioning, audience, tone of voice, ad examples, technical stack and SEO) for marketers, agencies and AI developers. It offers a REST extraction API authenticated with bce_-prefixed API keys and a remote OAuth-protected MCP server, listed in the official MCP Registry, that brings cached and approved brand records into AI assistants.
image: https://app.brandextractor.io/brand-extractor-icon-512-v2.png
json_schemas:
- name: PostApiV1ExtractRequest
  property_count: 1
  slug: brandextractor-io-post-api-v1-extract-request
- name: PostApiV1ExtractResponse
  property_count: 1
  slug: brandextractor-io-post-api-v1-extract-response
jsonld:
- class_count: 2
  name: Brandextractor Io Context
  property_count: 2
  slug: brandextractor-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.brandextractor.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: Brand Extractor MCP Server
  slug: io-brandextractor-brandextractor
modified: '2026-12-24'
name: Brand Extractor
nav: Providers
network: true
overview: 'Brand Extractor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Branding, Brand Identity, Marketing, and Artificial Intelligence.


  The Brand Extractor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brand Extractor''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: Brand Extractor Plans Pricing
  plan_count: 4
  slug: brandextractor-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Brand Extractor Rate Limits
  slug: brandextractor-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Brand Extractor API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: brandextractor-io-rules
scopes:
- name: Brand Extractor Scopes
  scope_count: 1
  slug: brandextractor-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 15.1
      score: 31.6
      weight: 0.15
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 42.9
  provenance:
    conformance: first-party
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
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Brand Extractor Authentication
  slug: brandextractor-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Brand Extractor Domain Security
  slug: brandextractor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: extract-brand-context
  slug: brandextractor-io-extract-brand-context
  url: https://artifacts.apis.io/brandextractor-io/skills/brandextractor-io-extract-brand-context.md
slug: brandextractor-io
tags:
- Company
- Branding
- Brand Identity
- Marketing
- Artificial Intelligence
- MCP
- Web Extraction
website: https://www.brandextractor.io/
---
