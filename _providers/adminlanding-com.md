---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_registry_listing: listed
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'AdminLanding — French Admin in English: Leases, Tax & Rental Tools'
  name: AdminLanding API
  slug: adminlanding-api
artifact_total: 7
common:
- group: auth
  title: ''
  type: Security
  url: https://www.adminlanding.com/privacy
- group: agent
  href: https://artifacts.apis.io/adminlanding-com/llms/adminlanding-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adminlanding-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/adminlanding-com/mcp/adminlanding-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adminlanding-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/adminlanding-com/well-known/adminlanding-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adminlanding-com-security.txt
- group: auth
  href: https://artifacts.apis.io/adminlanding-com/well-known/adminlanding-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adminlanding-com-api-security.txt
- group: auth
  href: https://artifacts.apis.io/adminlanding-com/well-known/adminlanding-com-adminlanding-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adminlanding-com-adminlanding-security.txt
- group: agent
  href: https://artifacts.apis.io/adminlanding-com/well-known/adminlanding-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adminlanding-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adminlanding-com/hosts/adminlanding-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adminlanding-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adminlanding-com/vendors/adminlanding-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adminlanding-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.adminlanding.com/login
- group: auth
  href: https://artifacts.apis.io/adminlanding-com/security/adminlanding-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adminlanding-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adminlanding-com/security/adminlanding-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adminlanding-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adminlanding.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adminlanding.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adminlanding.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adminlanding.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.adminlanding.com/contact
- group: commercial
  href: https://artifacts.apis.io/adminlanding-com/terms/adminlanding-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adminlanding-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adminlanding-com/privacy/adminlanding-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adminlanding-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adminlanding-com/eligibility/adminlanding-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adminlanding-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adminlanding-com/ai-preferences/adminlanding-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adminlanding-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adminlanding-com/data-license/adminlanding-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adminlanding-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: MCP tools/list endpoint requires authentication (Bearer token) and no public OpenAPI spec is available.
  evidence:
  - status: 406
    url: https://www.adminlanding.com/mcp
  reason: auth-required
  state: gated
created: '2026-10-31'
description: AdminLanding is a bilingual French‑administration SaaS that helps residents and expats generate legally‑valid leases, rent receipts, tax forms and other official documents. The platform guides users step‑by‑step through more than 25 French government portals, offering free tools and paid packs. Founded by Julien Maurice, the service provides English‑language explanations while all generated documents remain in French to satisfy legal requirements. It includes mobile apps, a Chrome extension, and a secure EU‑hosted backend with AES‑256 encryption.
image: https://www.adminlanding.com/2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.adminlanding.com requiring OAuth.
  name: AdminLanding MCP Server
  slug: adminlanding-com-mcp-yml
modified: '2026-10-31'
name: AdminLanding
nav: Providers
network: true
overview: 'AdminLanding is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, French Administration, Real Estate, and Tax.


  AdminLanding''s developer surface includes pricing, support, and 20 more developer resources.'
plans:
- name: AdminLanding Plans Pricing
  plan_count: 0
  slug: adminlanding-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: AdminLanding Rate Limits
  slug: adminlanding-com-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adminlanding-com/adminlanding-com-2026-12-08T091201.png
security:
- kind: authentication
  name: AdminLanding Authentication
  slug: adminlanding-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdminLanding Domain Security
  slug: adminlanding-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AdminLanding Vulnerability Disclosure
  slug: adminlanding-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: adminlanding-com
tags:
- Software-as-a-Service
- French Administration
- Real Estate
- Tax
website: https://adminlanding.com/
---
