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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets Claude, ChatGPT or any MCP client work inside a Custodo organisation with the connecting user's own permissions -- finding documents and messages, updati
  name: Custodo MCP Server
  slug: custodo-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/custodo-ai/rate-limits/custodo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/custodo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/custodo-ai/plans/custodo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/custodo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/custodo-ai/conventions/custodo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/custodo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/custodo-ai/authentication/custodo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/custodo-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/custodo-ai/conformance/custodo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/custodo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/custodo-ai/llms/custodo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/custodo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/custodo-ai/mcp/custodo-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/custodo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/custodo-ai/mcp/custodo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/custodo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/custodo-ai/well-known/custodo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/custodo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/custodo-ai/hosts/custodo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/custodo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/custodo-ai/integrations/custodo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/custodo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/custodo-ai/vendors/custodo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/custodo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/custodo-ai/security/custodo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/custodo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://custodo.ai/
- group: docs
  title: AI Assistants (MCP) connection guide
  type: Documentation
  url: https://custodo.ai/en/ai-assistants/
- group: commercial
  title: ''
  type: Pricing
  url: https://custodo.ai/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.custodo.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://custodo.ai/termini
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://custodo.ai/privacy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@custodoai
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/it/app/custodo/id6806933405
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=it.custodo
- group: commercial
  href: https://artifacts.apis.io/custodo-ai/terms/custodo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/custodo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/custodo-ai/privacy/custodo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/custodo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/custodo-ai/eligibility/custodo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/custodo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/custodo-ai/ai-preferences/custodo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/custodo-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/custodo-ai/data-license/custodo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/custodo-ai-data-license.yml
created: '2026-11-04'
description: Custodo (custodo.ai) is an Italian cloud business-management platform for small and medium-sized businesses that replaces paper and spreadsheets with documents, tasks and approvals in a single workspace. Its modules cover document archiving with AI data extraction, legally compliant digital preservation (AgID guidelines), protocols, eIDAS qualified e-signatures, contacts and CRM, orders, warehouse, email/PEC and WhatsApp, tasks, checklists, calendars, workflows, expense reports, time and attendance, and AI assistants that connect Claude, ChatGPT and other Model Context Protocol (MCP) clients. The service is provided by Archiva Srl, Villafranca di Verona (VR), Italy, and is offered via web, iOS and Android apps.
image: https://custodo.ai/img/og-custodo.8724b5642678.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.custodo.ai over streamable HTTP requiring OAuth; 372 tools listed.
  name: Custodo MCP Server
  slug: ai-custodo-custodo
modified: '2026-11-04'
name: Custodo
nav: Providers
network: true
overview: 'Custodo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Management, Business Management, Small Business, and Digital Preservation.


  Custodo''s developer surface includes authentication, documentation, pricing, YouTube channel, and 23 more developer resources.'
plans:
- name: Custodo Plans Pricing
  plan_count: 5
  slug: custodo-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Custodo Rate Limits
  slug: custodo-ai-rate-limits
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 17.9
      score: 22.0
      weight: 0.15
    base: 29.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.09
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Custodo Authentication
  slug: custodo-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Custodo Domain Security
  slug: custodo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: custodo-ai
tags:
- Company
- Document Management
- Business Management
- Small Business
- Digital Preservation
- E-Signature
- CRM
- Expense Management
- Time and Attendance
- AI Assistant
- MCP
- Italy
website: https://custodo.ai/
---
