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
  - rate-limits
  - security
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote Model Context Protocol endpoint served from Verto Education's own WordPress installation and advertised through RFC 9728 protected-resource metadata. Access requires an OAuth 2.0 access token
  name: Verto Education MCP Server
  slug: verto-education-mcp
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://vertoeducation.org/feed/
- group: auth
  href: https://artifacts.apis.io/verto-education/security/verto-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verto-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertoeducation.org/
- group: company
  title: ''
  type: Blog
  url: https://vertoeducation.org/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://vertoeducation.org/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://vertoeducation.org/getinfo/
- group: start
  title: ''
  type: SignUp
  url: https://vertoeducation.org/apply/
- group: commercial
  title: ''
  type: Pricing
  url: https://vertoeducation.org/abroad-locations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vertoeducation.org/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vertoeducation.org/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/verto-education/mcp/verto-education-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verto-education-mcp.yml
- group: agent
  href: https://artifacts.apis.io/verto-education/llms/verto-education-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verto-education-llms.txt
- group: agent
  href: https://artifacts.apis.io/verto-education/well-known/verto-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verto-education-well-known.yml
- group: auth
  href: https://artifacts.apis.io/verto-education/authentication/verto-education-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verto-education-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verto-education/scopes/verto-education-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/verto-education-scopes.yml
- group: design
  href: https://artifacts.apis.io/verto-education/conformance/verto-education-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verto-education-conformance.yml
- group: design
  href: https://artifacts.apis.io/verto-education/errors/verto-education-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verto-education-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verto-education/conventions/verto-education-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verto-education-conventions.yml
- group: design
  href: https://artifacts.apis.io/verto-education/lifecycle/verto-education-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verto-education-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/verto-education/rate-limits/verto-education-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verto-education-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/verto-education/plans/verto-education-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verto-education-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/verto-education/packages/verto-education-packages.yml
  title: ''
  type: Packages
  url: packages/verto-education-packages.yml
- group: commercial
  href: https://artifacts.apis.io/verto-education/terms/verto-education-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verto-education-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verto-education/privacy/verto-education-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verto-education-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/verto-education/eligibility/verto-education-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/verto-education-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/verto-education/data-license/verto-education-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verto-education-data-license.yml
created: '2026-09-02'
description: 'Verto Education is a US study-abroad provider, founded in 2017, that sells a first year of college taken overseas. Students spend one, two or three semesters in Buenos Aires, Prague, London, Florence or Seville, earn up to 16 US-transferable credits per semester through academic provider the University of New Haven, and transfer into one of 60+ partner colleges, in some cases with guaranteed admission. Verto runs no developer programme and publishes no OpenAPI, documentation portal or SDK. It does, however, serve a real agent surface from its own domain: a remote Model Context Protocol endpoint at /wp-json/mcp/mcp-oauth-server, discoverable through RFC 9728 protected-resource metadata and fronted by an OAuth 2.0 authorization server with PKCE, plus a Yoast-generated llms.txt. The MCP endpoint is live but OAuth-gated - tools/list returns 401 anonymously - so its tool schemas cannot be enumerated without credentials.'
image: https://vertoeducation.org/wp-content/uploads/VE-website-social-share-photos-HOMEPAGE.png
layout: provider
mcp_servers:
- description: Verto Education serves a remote Model Context Protocol endpoint from its own WordPress installation at https://vertoeducation.org/wp-json/mcp/mcp-oauth-server. It was discovered from the RFC 9728 prot
  name: Verto Education MCP Server
  slug: verto-education-mcp-server
modified: '2026-10-06'
name: Verto Education
nav: Providers
network: true
overview: 'Verto Education is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Higher Education, Study Abroad, and College Admissions.


  Verto Education''s developer surface includes engineering blog, support, signup flow, pricing, authentication, and 21 more developer resources.'
plans:
- name: Verto Education Plans Pricing
  plan_count: 0
  slug: verto-education-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Verto Education Rate Limits
  slug: verto-education-rate-limits
scopes:
- name: Verto Education Scopes
  scope_count: 1
  slug: verto-education-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 18.4
      score: 30.2
      weight: 0.15
    base: 23.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.95
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verto-education/verto-education-2026-10-11T132918.png
security:
- kind: authentication
  name: Verto Education Authentication
  slug: verto-education-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Verto Education Domain Security
  slug: verto-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verto-education
tags:
- Company
- Education
- Higher Education
- Study Abroad
- College Admissions
- Students
- Travel
- MCP
- OAuth
- Agents
- Authentication
website: https://vertoeducation.org/
---
