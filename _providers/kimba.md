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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://kimba.ai/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://kimba.ai/
- group: company
  title: ''
  type: Blog
  url: https://kimba.ai/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://kimba.ai/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kimba.ai/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kimba.ai/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://kimba.ai/account
- group: agent
  href: https://artifacts.apis.io/kimba/mcp/kimba-mcp.yml
  title: Kimba UCP Shopping MCP
  type: MCPServer
  url: mcp/kimba-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kimba/well-known/kimba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kimba-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kimba/authentication/kimba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kimba-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kimba/scopes/kimba-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kimba-scopes.yml
- group: design
  href: https://artifacts.apis.io/kimba/conventions/kimba-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kimba-conventions.yml
- group: agent
  href: https://artifacts.apis.io/kimba/llms/kimba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kimba-llms.txt
- group: auth
  href: https://artifacts.apis.io/kimba/security/kimba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kimba-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kimba/terms/kimba-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kimba-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kimba/privacy/kimba-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kimba-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kimba/eligibility/kimba-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kimba-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kimba/data-license/kimba-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kimba-data-license.yml
created: '2026-07-17'
description: Kimba is an AI-powered sleep technology company building a bedside device that uses personalized scent therapy to improve sleep quality. The device reads biometric data from wearables (Oura, WHOOP, Apple Watch, Garmin), monitors sleep architecture, breathing, movement and disturbances, and releases natural, water-based scent formulations at precise moments in the sleep cycle to enhance rest, reduce nighttime disruptions and support cognitive performance. Kimba is a Techstars-backed direct-to-consumer hardware and subscription brand whose online store runs on Shopify; it exposes an agent-facing commerce surface via the Universal Commerce Protocol (UCP), a hosted MCP endpoint, and Shopify Customer Account API (OIDC) authentication rather than a traditional developer API.
image: https://cdn.shopify.com/s/files/1/0767/5949/8890/files/black_logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at kimba.ai over HTTP; 5 tools listed.
  name: Kimba UCP Shopping MCP
  slug: kimba-ucp-shopping
modified: '2026-10-06'
name: Kimba
nav: Providers
network: true
overview: 'Kimba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep Technology, Consumer Hardware, Health and Wellness, and Artificial Intelligence.


  Kimba''s developer surface includes engineering blog, support, signup flow, authentication, and 14 more developer resources.'
random_paper: 36
scopes:
- name: Kimba Scopes
  scope_count: 4
  slug: kimba-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kimba/kimba-2026-08-07T171224.png
security:
- kind: authentication
  name: Kimba Authentication
  slug: kimba-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Kimba Domain Security
  slug: kimba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kimba
tags:
- Company
- Sleep Technology
- Consumer Hardware
- Health and Wellness
- Artificial Intelligence
- Wearables
- E-Commerce
- Agentic Commerce
website: https://kimba.ai/
---
