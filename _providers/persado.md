---
access_model:
  confidence: high
  label: Enterprise Contract
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.persado.com/contact
  - https://api.persado.com/.well-known/oauth-protected-resource
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A production remote Model Context Protocol server operated by Persado at https://api.persado.com/mcp. Discovered by probing the API host: the RFC 9728 protected-resource document names the resource ve'
  name: Persado MCP Gateway
  slug: persado-mcp-gateway
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.persado.com/
- group: agent
  href: https://artifacts.apis.io/persado/mcp/persado-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/persado-mcp.yml
- group: auth
  href: https://artifacts.apis.io/persado/authentication/persado-authentication.yml
  title: ''
  type: Authentication
  url: authentication/persado-authentication.yml
- group: auth
  href: https://artifacts.apis.io/persado/scopes/persado-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/persado-scopes.yml
- group: agent
  href: https://artifacts.apis.io/persado/well-known/persado-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/persado-well-known.yml
- group: agent
  href: https://artifacts.apis.io/persado/llms/persado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/persado-llms.txt
- group: build
  href: https://artifacts.apis.io/persado/packages/persado-packages.yml
  title: ''
  type: Packages
  url: packages/persado-packages.yml
- group: build
  href: https://artifacts.apis.io/persado/packages/persado-packages.yml
  title: ''
  type: SDKs
  url: packages/persado-packages.yml
- group: design
  href: https://artifacts.apis.io/persado/conventions/persado-conventions.yml
  title: ''
  type: Conventions
  url: conventions/persado-conventions.yml
- group: design
  href: https://artifacts.apis.io/persado/lifecycle/persado-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/persado-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/persado/plans/persado-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/persado-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/persado/rate-limits/persado-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/persado-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/persado/security/persado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/persado-domain-security.yml
- group: design
  href: https://artifacts.apis.io/persado/conformance/persado-conformance.yml
  title: ''
  type: Conformance
  url: conformance/persado-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.persado.com/platform
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/persado
- group: company
  title: ''
  type: Blog
  url: https://www.persado.com/articles
- group: start
  title: ''
  type: Login
  url: https://myaccount.persado.com/realms/persado-portal/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.persado.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.persado.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/persado/terms/persado-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/persado-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/persado/privacy/persado-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/persado-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/persado/eligibility/persado-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/persado-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/persado/data-license/persado-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/persado-data-license.yml
created: '2026-07-17'
description: Persado is an enterprise AI platform for regulated brands that generates, scores, and deploys compliant marketing and customer-communication language at scale, serving banking, credit cards, credit unions, fintech, insurance, and mortgage. Its products — Create, Optimize, and Automate — combine domain-specific language models with a multi-agent performance, brand, and compliance review, and deploy through native connectors for Salesforce Marketing Cloud, Adobe Campaign, Adobe Target, Braze, Responsys, and Optimizely. Persado runs a production remote Model Context Protocol server, the "Persado MCP Gateway", at https://api.persado.com/mcp, protected by OAuth 2.1 with PKCE, dynamic client registration, and an mcp:tools scope issued by a Keycloak realm on myaccount.persado.com. That agent surface is undocumented — Persado publishes no developer portal, API reference, OpenAPI, or pricing — and was found by probing the API host directly. Persado also ships a first-party Enterprise
  API Mobile SDK for iOS and Android, though neither build is installable from a public package registry. This profile was surfaced as a portfolio company of bain-capital-ventures and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/persado.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.persado.com over HTTP requiring OAuth.
  name: Persado MCP Gateway (Production)
  slug: persado-mcp-gateway-production
modified: '2026-08-13'
name: Persado
nav: Providers
network: true
overview: 'Persado is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Artificial Intelligence, Generative AI, and Marketing.


  Persado''s developer surface includes authentication, engineering blog, and 22 more developer resources.'
plans:
- name: Persado Plans Pricing
  plan_count: 0
  slug: persado-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Persado Rate Limits
  slug: persado-rate-limits
scopes:
- name: Persado Scopes
  scope_count: 3
  slug: persado-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 17.9
      score: 31.4
      weight: 0.15
    base: 23.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 25.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/persado/persado-2026-09-02T151105.png
security:
- kind: authentication
  name: Persado Authentication
  slug: persado-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Persado Domain Security
  slug: persado-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: persado
tags:
- Company
- Ai Apps
- Artificial Intelligence
- Generative AI
- Marketing
- Customer Engagement
- Content Generation
- Personalization
- Agents
- MCP
- Compliance
- Financial Services
website: https://www.persado.com/
---
