---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON-RPC MCP server for Studio Pro customers to integrate AI agents.
  name: 2nd Brick MCP
  slug: 2nd-brick-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/2ndbrick-com/plans/2ndbrick-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2ndbrick-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/2ndbrick-com/llms/2ndbrick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/2ndbrick-com-llms.txt
- group: build
  href: https://artifacts.apis.io/2ndbrick-com/mcp/2ndbrick-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/2ndbrick-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/2ndbrick-com/mcp/2ndbrick-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/2ndbrick-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/2ndbrick-com/well-known/2ndbrick-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/2ndbrick-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/2ndbrick-com/hosts/2ndbrick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/2ndbrick-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/2ndbrick-com/vendors/2ndbrick-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/2ndbrick-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://2ndbrick.com/terms
- group: operate
  title: ''
  type: Support
  url: https://2ndbrick.com/support
- group: start
  title: ''
  type: SignUp
  url: https://2ndbrick.com/sign-up?redirect_url=%2Fpricing
- group: docs
  title: ''
  type: Documentation
  url: https://2ndbrick.com/guides/company-brick-set-brief
- group: auth
  href: https://artifacts.apis.io/2ndbrick-com/security/2ndbrick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2ndbrick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://2ndbrick.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://2ndbrick.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://2ndbrick.com/privacy
- group: commercial
  href: https://artifacts.apis.io/2ndbrick-com/terms/2ndbrick-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/2ndbrick-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/2ndbrick-com/privacy/2ndbrick-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/2ndbrick-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/2ndbrick-com/eligibility/2ndbrick-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/2ndbrick-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/2ndbrick-com/ai-preferences/2ndbrick-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/2ndbrick-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/2ndbrick-com/data-license/2ndbrick-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/2ndbrick-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found on any discovered host.
  evidence:
  - status: 404
    url: https://2ndbrick.com/openapi.json
  - status: 0
    url: https://api.2ndbrick.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 2nd Brick designs custom LEGO brick sets for businesses, from logos and mascots to client gifts. Send a brief for a design by email in 12–24 hours, or design your own with AI. The service offers quick turnaround, AI‑assisted design tools, and a studio for ordering finished kits, targeting corporate branding, promotional gifts, and personal projects.
image: https://2ndbrick.com/og-image-v10.png
layout: provider
mcp_servers:
- description: Remote MCP server at 2ndbrick.com.
  name: 2nd Brick MCP Server
  slug: 2ndbrick-com-mcp-yml
modified: '2026-10-31'
name: 2nd Brick
nav: Providers
network: true
overview: '2nd Brick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Custom, LEGO, Design, E-Commerce, and Artificial Intelligence.


  2nd Brick''s developer surface includes support, signup flow, documentation, pricing, and 16 more developer resources.'
plans:
- name: 2nd Brick Plans Pricing
  plan_count: 1
  slug: 2ndbrick-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/2ndbrick-com/2ndbrick-com-2026-12-08T090451.png
security:
- kind: domain-security
  name: 2nd Brick Domain Security
  slug: 2ndbrick-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 2ndbrick-com
tags:
- Custom
- LEGO
- Design
- E-Commerce
- Artificial Intelligence
website: https://2ndbrick.com/
---
