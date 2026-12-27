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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An OAuth 2.1-protected Model Context Protocol (MCP) server exposed on DispatchHealth''s own host by the WordPress MCP adapter running on www.dispatchhealth.com. Discovery is fully machine-readable: RFC'
  name: DispatchHealth MCP Server
  slug: dispatchhealth-mcp-server
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/dispatchhealth/security/dispatchhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dispatchhealth-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dispatchhealth/mcp/dispatchhealth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dispatchhealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dispatchhealth/well-known/dispatchhealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dispatchhealth-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dispatchhealth/authentication/dispatchhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dispatchhealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dispatchhealth/scopes/dispatchhealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dispatchhealth-scopes.yml
- group: design
  href: https://artifacts.apis.io/dispatchhealth/conformance/dispatchhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dispatchhealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dispatchhealth/security/dispatchhealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dispatchhealth-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dispatchhealth.com/
- group: agent
  href: https://artifacts.apis.io/dispatchhealth/llms/dispatchhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dispatchhealth-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.dispatchhealth.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/dispatchhealth_stock/
- group: company
  title: ''
  type: About
  url: https://www.dispatchhealth.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.dispatchhealth.com/blog/
- group: company
  title: ''
  type: Press
  url: https://www.dispatchhealth.com/press-room/
- group: operate
  title: ''
  type: Support
  url: https://www.dispatchhealth.com/get-in-touch/
- group: operate
  title: ''
  type: FAQ
  url: https://www.dispatchhealth.com/faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dispatchhealth.com/cost-insurance-coverage/
- group: start
  title: ''
  type: SignUp
  url: https://request.dispatchhealth.com/
- group: start
  title: ''
  type: Login
  url: https://express.dispatchhealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dispatchhealth.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dispatchhealth.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DispatchHealth
- group: company
  title: ''
  type: Partners
  url: https://www.dispatchhealth.com/partners/
- group: other
  title: ''
  type: Technology
  url: https://www.dispatchhealth.com/technology/
- group: company
  title: ''
  type: Careers
  url: https://www.dispatchhealth.com/careers/
- group: other
  title: ''
  type: Locations
  url: https://www.dispatchhealth.com/locations/
- group: commercial
  href: https://artifacts.apis.io/dispatchhealth/terms/dispatchhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dispatchhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dispatchhealth/privacy/dispatchhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dispatchhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dispatchhealth/eligibility/dispatchhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dispatchhealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dispatchhealth/data-license/dispatchhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dispatchhealth-data-license.yml
created: '2026-07-31'
description: DispatchHealth is a Denver, Colorado-based provider of complex medical care in the home, founded in 2013 and merged with Medically Home in June 2025 to create one of the largest hospital-at-home platforms in the United States. The combined company delivers same-day urgent care, hospital-alternative (hospital-at-home) care, transitional and recovery care across roughly 50 metropolitan areas in partnership with nearly 40 health systems and national payers. Its CESIA technology platform handles rules-based and AI-assisted care planning, dispatching, routing, scheduling, care-team status, real-time two-way patient communications and field equipment tracking, and is designed to integrate with a partner health system's existing EMR rather than replace it. DispatchHealth partners access the platform through the Dispatch Express portal and patients through an online request flow; the company publishes no public developer portal, API documentation, or machine-readable API contract as
  of this profiling pass.
image: https://www.dispatchhealth.com/wp-content/uploads/2025/07/dispatchhealth-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.dispatchhealth.com.
  name: DispatchHealth MCP Server
  slug: dispatchhealth-mcp-yml
modified: '2026-07-31'
name: DispatchHealth
nav: Providers
network: true
overview: 'DispatchHealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Systems, Hospital at Home, and Home Care.


  DispatchHealth''s developer surface includes authentication, engineering blog, support, FAQ, pricing, signup flow, and 24 more developer resources.'
random_paper: 38
scopes:
- name: DispatchHealth Scopes
  scope_count: 1
  slug: dispatchhealth-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.8
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dispatchhealth/dispatchhealth-2026-08-07T164356.png
security:
- kind: authentication
  name: DispatchHealth Authentication
  slug: dispatchhealth-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: DispatchHealth Domain Security
  slug: dispatchhealth-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: DispatchHealth Trust Center
  slug: dispatchhealth-trust-center
  summary_line: trust center published
slug: dispatchhealth
tags:
- Company
- Healthcare
- Health Systems
- Hospital at Home
- Home Care
- Urgent Care
- Care Delivery
- Medical Services
- Telehealth
- Digital Health
website: https://www.dispatchhealth.com/
---
