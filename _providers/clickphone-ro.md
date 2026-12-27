---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 13.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'HTTP SMS API (version 2.0) for sending SMS to any Romanian mobile network from an application: POST /api/v2/sms sends one message (JSON body telefon, text, optional url for a delivery-status POST call'
  name: ClickPhone SMS API
  slug: clickphone-sms-api
- description: Public, unauthenticated remote MCP server (JSON-RPC over HTTP, serverInfo clickphone 1.0.0, protocol 2025-06-18) that lets AI assistants query ClickPhone's public site data. tools/list returned 8 tool
  name: ClickPhone MCP Server
  slug: clickphone-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/clickphone-ro/plans/clickphone-ro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clickphone-ro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clickphone-ro/conventions/clickphone-ro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clickphone-ro-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clickphone-ro/authentication/clickphone-ro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickphone-ro-authentication.yml
- group: design
  href: https://artifacts.apis.io/clickphone-ro/errors/clickphone-ro-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clickphone-ro-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/clickphone-ro/llms/clickphone-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickphone-ro-llms.txt
- group: agent
  href: https://artifacts.apis.io/clickphone-ro/mcp/clickphone-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clickphone-ro-mcp.yml
- group: other
  href: https://artifacts.apis.io/clickphone-ro/hosts/clickphone-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickphone-ro-hosts.yml
- group: auth
  href: https://artifacts.apis.io/clickphone-ro/security/clickphone-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickphone-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clickphone.ro/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clickphone.ro/sms-api.html
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://www.clickphone.ro/mcp.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.clickphone.ro/llms.txt
- group: agent
  title: ''
  type: LLMsFullTxt
  url: https://www.clickphone.ro/llms-full.txt
- group: operate
  title: ''
  type: Support
  url: https://www.clickphone.ro/support.html
- group: operate
  title: ''
  type: Contact
  url: https://www.clickphone.ro/contact.html
- group: company
  title: ''
  type: AboutUs
  url: https://www.clickphone.ro/despre.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clickphone.ro/call_rates.html
- group: start
  title: ''
  type: SignUp
  url: https://www.clickphone.ro/inscriere.html
- group: start
  title: ''
  type: Login
  url: https://www.clickphone.ro/login.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clickphone.ro/termeni_conditii.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clickphone.ro/protectia_datelor.html
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.clickphone.ro/cookies.html
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/clickphone.ro
- group: commercial
  href: https://artifacts.apis.io/clickphone-ro/terms/clickphone-ro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clickphone-ro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clickphone-ro/eligibility/clickphone-ro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clickphone-ro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clickphone-ro/data-license/clickphone-ro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clickphone-ro-data-license.yml
created: '2026-11-04'
description: ClickPhone is the Romanian cloud telephony service for businesses operated by Caro Network SRL (CUI 17072761, Bucharest), an ANCOM-authorized electronic communications provider. It offers a cloud PBX (ClickPBX) from a single line up to a full call center with queues, IVR and CRM integration, SIP Trunk for existing PBXs, Romanian fixed and mobile numbers, voice and SMS traffic, bulk SMS and an HTTP SMS API, RoboCall automated dialing, AI call transcription and analysis, SIP connection of numbers to AI voice agents, and a public MCP connector that lets AI assistants query its rates, packages and setup guides.
examples:
- key_count: 6
  name: ClickPhone Api V2 Index
  slug: clickphone-ro-api-v2-index
image: https://www.clickphone.ro/images/clickphone_logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.clickphone.ro; 8 tools listed.
  name: ClickPhone MCP Server
  slug: clickphone-mcp-server
modified: '2026-11-04'
name: ClickPhone
nav: Providers
network: true
overview: 'ClickPhone is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, VoIP, Cloud PBX, and SIP Trunk.


  ClickPhone''s developer surface includes authentication, documentation, support, pricing, signup flow, and 21 more developer resources.'
plans:
- name: ClickPhone Plans Pricing
  plan_count: 1
  slug: clickphone-ro-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: ClickPhone Rate Limits
  slug: clickphone-ro-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 20.4
      score: 14.0
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClickPhone Authentication
  slug: clickphone-ro-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClickPhone Domain Security
  slug: clickphone-ro-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: clickphone-ro
tags:
- Company
- Telecommunications
- VoIP
- Cloud PBX
- SIP Trunk
- SMS
- Call Center
- MCP
- Romania
website: https://www.clickphone.ro/
---
