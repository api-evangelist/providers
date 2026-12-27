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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Supplier price comparison API
  name: PayloadPier API
  slug: payloadpier-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/payloadpier/conformance/payloadpier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payloadpier-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/payloadpier/plans/payloadpier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payloadpier-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payloadpier/conventions/payloadpier-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payloadpier-conventions.yml
- group: design
  href: https://artifacts.apis.io/payloadpier/conventions/payloadpier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payloadpier-conventions.yml
- group: auth
  href: https://artifacts.apis.io/payloadpier/authentication/payloadpier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payloadpier-authentication.yml
- group: agent
  href: https://artifacts.apis.io/payloadpier/llms/payloadpier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payloadpier-llms.txt
- group: build
  href: https://artifacts.apis.io/payloadpier/mcp/payloadpier-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/payloadpier-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/payloadpier/mcp/payloadpier-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/payloadpier-mcp.yml
- group: other
  href: https://artifacts.apis.io/payloadpier/hosts/payloadpier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payloadpier-hosts.yml
- group: other
  href: https://artifacts.apis.io/payloadpier/vendors/payloadpier-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payloadpier-vendors.yml
- group: auth
  href: https://artifacts.apis.io/payloadpier/security/payloadpier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payloadpier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payloadpier.com
- group: docs
  title: ''
  type: Documentation
  url: https://payloadpier.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://payloadpier.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://payloadpier.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payloadpier.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payloadpier.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://payloadpier.com/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://payloadpier.com/start
- group: docs
  title: ''
  type: Documentation
  url: https://payloadpier.com/docs
- group: commercial
  href: https://artifacts.apis.io/payloadpier/terms/payloadpier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payloadpier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payloadpier/privacy/payloadpier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payloadpier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payloadpier/eligibility/payloadpier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payloadpier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/payloadpier/ai-preferences/payloadpier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/payloadpier-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/payloadpier/data-license/payloadpier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payloadpier-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://payloadpier.com/api/mcp
  - status: 200
    url: https://payloadpier.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: PayloadPier provides APIs that enable businesses to compare supplier price lists (CSV, XLSX, JSON) by exact SKU, revealing pack‑size changes, unit‑cost increases, minimum‑order differences, and optional gross‑margin impact. Users can upload files via a web UI or send structured JSON, receiving detailed change reports. Pricing includes a free sample, prepaid comparison credits at $0.25 each, or subscription plans starting at $9/month for 50 comparisons. The service emphasizes transparent purchasing decisions and integrates with existing workflows through a RESTful API.
layout: provider
mcp_servers:
- description: Remote MCP server at payloadpier.com requiring an API key.
  name: PayloadPier MCP Server
  slug: payloadpier-mcp-yml
modified: '2026-10-19'
name: PayloadPier
nav: Providers
network: true
overview: 'PayloadPier publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pricing, Supplier Comparison, and Data Processing.


  PayloadPier''s developer surface includes authentication, documentation, pricing, support, signup flow, getting-started guide, and 19 more developer resources.'
plans:
- name: PayloadPier Plans Pricing
  plan_count: 4
  slug: payloadpier-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 30.3
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/payloadpier/payloadpier-2026-11-03T141019.png
security:
- kind: authentication
  name: PayloadPier Authentication
  slug: payloadpier-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PayloadPier Domain Security
  slug: payloadpier-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: payloadpier
tags:
- Company
- Pricing
- Supplier Comparison
- Data Processing
website: https://payloadpier.com
---
