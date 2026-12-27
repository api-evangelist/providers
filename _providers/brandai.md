---
access_model:
  confidence: high
  label: Demo-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://brand.ai/faq/
  - https://brand.ai/book-a-demo/
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A hosted, remote Model Context Protocol server that lets an AI agent read a company''s Brand OS — brands, machine-readable brand rules and artifacts — and write back Brand Check validations, artifacts '
  name: Brand.ai MCP Server
  slug: brandai-mcp-server
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://brand.ai
- group: company
  title: ''
  type: Blog
  url: https://brand.ai/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brand.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brand.ai/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brand.ai/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://brand.ai/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.brand.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://brand.ai/security/
- group: auth
  href: https://artifacts.apis.io/brandai/security/brandai-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/brandai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/brandai/lifecycle/brandai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/brandai/lifecycle/brandai-lifecycle.yml
  title: Status page artifact
  type: StatusPage
  url: lifecycle/brandai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/brandai/security/brandai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brandai/llms/brandai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandai-llms.txt
- group: agent
  href: https://artifacts.apis.io/brandai/mcp/brandai-mcp.yml
  title: Brand.ai MCP server
  type: MCPServer
  url: mcp/brandai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandai/well-known/brandai-well-known.yml
  title: Well-known discovery probe
  type: WellKnown
  url: well-known/brandai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brandai/authentication/brandai-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/brandai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandai/scopes/brandai-scopes.yml
  title: OAuth scopes
  type: OAuthScopes
  url: scopes/brandai-scopes.yml
- group: design
  href: https://artifacts.apis.io/brandai/conformance/brandai-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/brandai-conformance.yml
- group: design
  href: https://artifacts.apis.io/brandai/errors/brandai-problem-types.yml
  title: Error envelope catalog
  type: ErrorCatalog
  url: errors/brandai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandai/conventions/brandai-conventions.yml
  title: API conventions
  type: Conventions
  url: conventions/brandai-conventions.yml
- group: build
  href: https://artifacts.apis.io/brandai/packages/brandai-packages.yml
  title: Client library survey
  type: Packages
  url: packages/brandai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/brandai/plans/brandai-plans-pricing.yml
  title: Plans and pricing
  type: Plans
  url: plans/brandai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brandai/rate-limits/brandai-rate-limits.yml
  title: Rate limits
  type: RateLimits
  url: rate-limits/brandai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandai/terms/brandai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brandai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brandai/privacy/brandai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brandai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brandai/compliance/brandai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brandai-compliance.yml
- group: other
  href: https://artifacts.apis.io/brandai/eligibility/brandai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brandai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brandai/ai-preferences/brandai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brandai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brandai/data-license/brandai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brandai-data-license.yml
created: '2026-07-17'
description: 'Brand.ai (Access to Tools Inc.) is a San Francisco-based AI platform that turns a company''s brand into machine-readable infrastructure — "your brand, as source code" — so that every team, tool and AI agent works from one enforced brand context. The product has two halves: Brand OS, which structures brand data through Brand Foundation (guidelines compiled into machine-readable rules), Brand Ontology (150+ perception dimensions), Daily Signals and OAuth-connected applications (Figma, Notion, Google Drive, Slack, Shopify); and Brand Studio, which executes on it through Assistant (built on Claude), the Canvas visual strategy sandbox, Projects and Brand Check pre-launch risk validation. Founded in 2024 and backed by Uncork Capital, it targets brand leaders, agencies and enterprise teams. Brand.ai publishes no developer portal, no OpenAPI and no SDKs, and the product itself is demo-gated with no self-serve sign-up or published pricing — but it does operate a real hosted remote MCP
  server at https://app.brand.ai/api/mcp, gated by a full OAuth 2.0 / OpenID Connect authorization server with open Dynamic Client Registration and nine Brand OS resource scopes. Security posture is published: SOC 2 Type II, GDPR, CCPA, a Vanta trust center and a public status page.'
image: https://cdn.sanity.io/images/3zwn2ers/fullsite/1e9606e67a676cbdfd3d4d66f10f4184e9bf7c8f-1800x942.png?w=1200&auto=format
layout: provider
mcp_servers:
- description: Remote MCP server at app.brand.ai over HTTP requiring OAuth.
  name: Brand.ai MCP Server
  slug: brand-ai-mcp
modified: '2026-08-13'
name: Brand.ai
nav: Providers
network: true
overview: 'Brand.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Management, Artificial Intelligence, Marketing, and Software-as-a-Service.


  Brand.ai''s developer surface includes engineering blog, authentication, and 27 more developer resources.'
plans:
- name: Brand.ai Plans Pricing
  plan_count: 0
  slug: brandai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Brand.ai Rate Limits
  slug: brandai-rate-limits
scopes:
- name: Brand.ai Scopes
  scope_count: 13
  slug: brandai-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 25.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brandai/brandai-2026-10-11T183922.png
security:
- kind: authentication
  name: Brand.ai Authentication
  slug: brandai-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Brand.ai Domain Security
  slug: brandai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Brand.ai Trust Center
  slug: brandai-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
slug: brandai
tags:
- Company
- Brand Management
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Brand Operating System
- AI Agents
- Design
- MCP
- Brand Governance
- Brand Intelligence
website: https://brand.ai
---
