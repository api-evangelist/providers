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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Contra Agentic Access
  operation_count: 3
  slug: contra-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://contra.com/public-api
  baseurl_source: declared
  description: The Public Api API from Contra — 3 operation(s) for public api.
  name: Contra Public Api
  slug: contra-public-api-api
artifact_total: 15
collections:
- collection_type: open
  name: Contra Public Public Api API
  slug: open-contra-public-api-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.contra.com/
- group: agent
  href: https://artifacts.apis.io/contra/agentic-access/contra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contra-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/contra/plans/contra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contra-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contra/rules/contra-rules.yml
  title: ''
  type: Spectral
  url: rules/contra-rules.yml
- group: design
  href: https://artifacts.apis.io/contra/json-ld/contra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contra-context.jsonld
- group: design
  href: https://artifacts.apis.io/contra/vocabulary/contra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contra-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://contra.com/security/work
- group: other
  href: https://artifacts.apis.io/contra/hosts/contra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contra-hosts.yml
- group: build
  href: https://artifacts.apis.io/contra/integrations/contra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/contra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contra/vendors/contra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contra-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.contra.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.contra.com/en/articles/9322381-onboarding-and-completing-your-profile
- group: auth
  href: https://artifacts.apis.io/contra/security/contra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contra-trust-center.yml
- group: other
  href: https://artifacts.apis.io/contra/overlays/contra-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contra-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://contra.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/contra/contra-sdk
- group: company
  title: ''
  type: Blog
  url: https://contra.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://contra.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://contra.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contra.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contra.com/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contra
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contra.com
- group: agent
  href: https://artifacts.apis.io/contra/mcp/contra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contra-mcp.yml
- group: auth
  href: https://artifacts.apis.io/contra/authentication/contra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contra/scopes/contra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contra-scopes.yml
- group: agent
  href: https://artifacts.apis.io/contra/well-known/contra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contra-well-known.yml
- group: build
  href: https://artifacts.apis.io/contra/packages/contra-packages.yml
  title: ''
  type: Packages
  url: packages/contra-packages.yml
- group: build
  href: https://artifacts.apis.io/contra/packages/contra-packages.yml
  title: ''
  type: SDKs
  url: packages/contra-packages.yml
- group: design
  href: https://artifacts.apis.io/contra/conformance/contra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contra-conformance.yml
- group: design
  href: https://artifacts.apis.io/contra/errors/contra-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/contra-error-codes.yml
- group: design
  href: https://artifacts.apis.io/contra/lifecycle/contra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contra/conventions/contra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contra-conventions.yml
- group: design
  href: https://artifacts.apis.io/contra/data-model/contra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contra-data-model.yml
- group: auth
  href: https://artifacts.apis.io/contra/security/contra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contra-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/contra/llms/contra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contra-llms.txt
- group: commercial
  href: https://artifacts.apis.io/contra/terms/contra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contra/privacy/contra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contra/eligibility/contra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contra/ai-preferences/contra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/contra/data-license/contra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contra-data-license.yml
created: '2026-07-17'
description: Contra is a professional network and freelance marketplace that connects independent talent with companies seeking next‑gen skills. Founded in 2019, it offers a commission‑free platform where freelancers can showcase portfolios, discover opportunities, and manage contracts and payments. The platform emphasizes flexibility, transparency, and a suite of tools that help creators and employers bring projects to life efficiently. In addition to its marketplace, Contra provides a read‑only public API that enables developers to access program listings, expert profiles, and filtering capabilities, complemented by SDKs and a hosted Model Context Protocol (MCP) server for advanced integrations. The service supports a wide range of industries, fostering collaboration and enabling remote work across global teams, while maintaining a focus on user privacy and data security.
image: https://contra.com/static/opengraph-assets/v2/fallbacks/contra-fallback-open-graph-image.png
json_schemas:
- name: ExpertProfileList
  property_count: 2
  slug: contra-expert-profile-list
- name: FilterListResponse
  property_count: 1
  slug: contra-filter-list-response
- name: ProgramSummaryResponse
  property_count: 1
  slug: contra-program-summary-response
jsonld:
- class_count: 7
  name: Contra Context
  property_count: 40
  slug: contra-context
layout: provider
mcp_servers:
- description: Remote MCP server at contra.com over HTTP.
  name: Contra MCP
  slug: contra-mcp
modified: '2026-09-16'
name: Contra
nav: Providers
network: true
overview: 'Contra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Api. Tagged areas include Company, Future Of Work, Freelance Marketplace, Talent, and Hiring.


  The Contra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contra''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, signup flow, authentication, and 34 more developer resources.'
plans:
- name: Contra Plans Pricing
  plan_count: 3
  slug: contra-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Contra API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: contra-rules
scopes:
- name: Contra Scopes
  scope_count: 1
  slug: contra-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 56.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.06
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 54.8
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/contra/contra-2026-07-25T210337.png
security:
- kind: authentication
  name: Contra Authentication
  slug: contra-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Contra Domain Security
  slug: contra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Contra Trust Center
  slug: contra-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: Find and filter experts in a Contra program
  slug: contra-find-experts
  url: https://artifacts.apis.io/contra/skills/contra-find-experts.md
slug: contra
tags:
- Company
- Future Of Work
- Freelance Marketplace
- Talent
- Hiring
- Professional Network
- MCP
- Developer API
website: https://contra.com
---
