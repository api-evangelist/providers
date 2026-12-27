---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shopify-native Universal Commerce Protocol (UCP) shopping surface for the Outlier storefront. Agents discover capabilities at /.well-known/ucp and transact via the hosted MCP endpoint (search_catalog,
  name: Outlier UCP Agent Commerce (MCP)
  slug: outlier-ucp-agent-commerce-mcp
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/outlier/security/outlier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outlier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outlier.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.outlier.org/agents.md
- group: start
  title: ''
  type: Login
  url: https://www.outlier.org/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outlier.org/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outlier.org/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/outlier/llms/outlier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outlier-llms.txt
- group: agent
  href: https://artifacts.apis.io/outlier/well-known/outlier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outlier-well-known.yml
- group: agent
  href: https://artifacts.apis.io/outlier/mcp/outlier-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outlier-mcp.yml
- group: auth
  href: https://artifacts.apis.io/outlier/authentication/outlier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outlier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/outlier/scopes/outlier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/outlier-scopes.yml
- group: design
  href: https://artifacts.apis.io/outlier/conventions/outlier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outlier-conventions.yml
- group: design
  href: https://artifacts.apis.io/outlier/lifecycle/outlier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/outlier-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/outlier/terms/outlier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outlier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outlier/eligibility/outlier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outlier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/outlier/ai-preferences/outlier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/outlier-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/outlier/data-license/outlier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outlier-data-license.yml
created: '2026-07-17'
description: 'Outlier is a consumer online-education company that delivers college-level, for-credit courses (Calculus, Psychology, Financial Accounting, Computer Science, Astronomy, Business, and Professional Communication) to high-school and independent learners through dual-enrollment partnerships, offering transferable credit from an accredited university. Outlier was surfaced as a portfolio company of GV (Google Ventures). Its public storefront at www.outlier.org runs on Shopify and exposes a real agent-commerce surface: an llms.txt / agents.md instruction file, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a hosted UCP shopping MCP endpoint at /api/ucp/mcp, and Shopify Customer Account OpenID Connect discovery at /.well-known/openid-configuration. This profile was enriched from those publicly served surfaces; there is no first-party developer/API program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outlier.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.outlier.org over HTTP; 5 tools listed.
  name: Outlier MCP Server
  slug: outlier-ucp-shopping
modified: '2026-07-20'
name: Outlier
nav: Providers
network: true
overview: 'Outlier is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, E-Learning, and Dual Enrollment.


  Outlier''s developer surface includes documentation, authentication, and 15 more developer resources.'
random_paper: 12
scopes:
- name: Outlier Scopes
  scope_count: 4
  slug: outlier-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outlier/outlier-2026-08-07T191059.png
security:
- kind: authentication
  name: Outlier Authentication
  slug: outlier-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Outlier Domain Security
  slug: outlier-domain-security
  summary_line: TLSv1.3 · HSTS
slug: outlier
tags:
- Company
- Consumer
- Education
- E-Learning
- Dual Enrollment
- E-Commerce
- Shopify
- Agentic Commerce
- MCP
website: https://www.outlier.org
---
