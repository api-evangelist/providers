---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Costa Rica business data — public remote MCP server (read-only, no auth required for search)
  name: Azul CR MCP
  slug: azul-cr-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/azul-cr/llms/azul-cr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azul-cr-llms.txt
- group: build
  href: https://artifacts.apis.io/azul-cr/mcp/azul-cr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azul-cr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azul-cr/mcp/azul-cr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azul-cr-mcp.yml
- group: other
  href: https://artifacts.apis.io/azul-cr/hosts/azul-cr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azul-cr-hosts.yml
- group: other
  href: https://artifacts.apis.io/azul-cr/vendors/azul-cr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azul-cr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/azul-cr/security/azul-cr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azul-cr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://azul.cr/
- group: docs
  title: ''
  type: Documentation
  url: https://azul.cr/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://azul.cr/llms.txt
- group: start
  title: ''
  type: Login
  url: https://azul.cr/business/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azul.cr/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://azul.cr/privacy
- group: operate
  title: ''
  type: Support
  url: https://azul.cr/preguntas
- group: commercial
  href: https://artifacts.apis.io/azul-cr/terms/azul-cr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azul-cr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azul-cr/privacy/azul-cr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azul-cr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azul-cr/eligibility/azul-cr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azul-cr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azul-cr/ai-preferences/azul-cr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azul-cr-ai-preferences.yml
created: '2026-11-02'
description: Azul CR es la plataforma de negocios de Costa Rica. Encuentra cualquier negocio, producto, oferta o empleo — al instante por WhatsApp. Directorio completo de Costa Rica. La plataforma de negocios de Costa Rica. Encuentra cualquier negocio — al instante por WhatsApp.
image: https://azul.cr/brand/azul-logo-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at azul.cr over HTTP; 6 tools listed.
  name: Azul CR MCP Server
  slug: azul-cr
modified: '2026-11-02'
name: Azul CR
nav: Providers
network: true
overview: 'Azul CR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, WhatsApp, Costa-Rica, Business, and Marketplace.


  Azul CR''s developer surface includes documentation, API reference, support, and 14 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/azul-cr/azul-cr-2026-12-08T193630.png
security:
- kind: domain-security
  name: Azul CR Domain Security
  slug: azul-cr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: azul-cr
tags:
- Directory
- WhatsApp
- Costa-Rica
- Business
- Marketplace
website: https://azul.cr/
---
