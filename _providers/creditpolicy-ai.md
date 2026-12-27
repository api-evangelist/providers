---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that brings the CreditPolicy.ai Australian lender policy library and the broker's own clients, scenarios and deals into Claude, ChatGPT, Perplexity, Cursor and other MCP clients. The
  name: CreditPolicy MCP Server (AI Connections)
  slug: creditpolicy-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/creditpolicy-ai/plans/creditpolicy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creditpolicy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creditpolicy-ai/conventions/creditpolicy-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creditpolicy-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/creditpolicy-ai/authentication/creditpolicy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creditpolicy-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/creditpolicy-ai/scopes/creditpolicy-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/creditpolicy-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/creditpolicy-ai/conformance/creditpolicy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creditpolicy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creditpolicy-ai/mcp/creditpolicy-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creditpolicy-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creditpolicy-ai/well-known/creditpolicy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creditpolicy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/creditpolicy-ai/hosts/creditpolicy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creditpolicy-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/creditpolicy-ai/integrations/creditpolicy-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creditpolicy-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creditpolicy-ai/vendors/creditpolicy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creditpolicy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/creditpolicy-ai/security/creditpolicy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creditpolicy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creditpolicy.ai/
- group: docs
  title: CreditPolicy MCP (AI Connections)
  type: Documentation
  url: https://creditpolicy.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://creditpolicy.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://creditpolicy.ai/signup
- group: start
  title: ''
  type: Login
  url: https://creditpolicy.ai/login
- group: operate
  title: ''
  type: Support
  url: https://creditpolicy.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creditpolicy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creditpolicy.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/creditpolicy-ai/terms/creditpolicy-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creditpolicy-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creditpolicy-ai/privacy/creditpolicy-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creditpolicy-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/creditpolicy-ai/eligibility/creditpolicy-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creditpolicy-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/creditpolicy-ai/ai-preferences/creditpolicy-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/creditpolicy-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/creditpolicy-ai/data-license/creditpolicy-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/creditpolicy-ai-data-license.yml
created: '2026-11-04'
description: CreditPolicy.ai is an AI workspace for Australian mortgage and finance brokers, operated by Genesis Chain Financial Group Pty Ltd (ABN 48 625 098 937), trading as CreditPolicy.ai and CreditPolicy.com.au. It lets brokers research lender policy with cited supporting sources, work through residential servicing scenarios, organise client profiles, fill forms and draft branded documents. It also offers Ask by Email and AI Connections, a CreditPolicy MCP server that brings the lender policy library and the broker's own clients and deals into Claude, ChatGPT, Perplexity, Cursor and other MCP clients.
image: https://creditpolicy.ai/app-icon-192.png
layout: provider
mcp_servers:
- description: Remote MCP server at creditpolicy.ai over streamable HTTP requiring OAuth; 19 tools listed.
  name: CreditPolicy MCP Server (AI Connections)
  slug: creditpolicy-mcp
modified: '2026-11-04'
name: CreditPolicy.ai
nav: Providers
network: true
overview: 'CreditPolicy.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Credit Policy, Lending, and Mortgage Brokers.


  CreditPolicy.ai''s developer surface includes authentication, documentation, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: CreditPolicy.ai Plans Pricing
  plan_count: 3
  slug: creditpolicy-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: CreditPolicy.ai Rate Limits
  slug: creditpolicy-ai-rate-limits
scopes:
- name: CreditPolicy.ai Scopes
  scope_count: 5
  slug: creditpolicy-ai-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 28.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CreditPolicy.ai Authentication
  slug: creditpolicy-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CreditPolicy.ai Domain Security
  slug: creditpolicy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creditpolicy-ai
tags:
- Company
- Artificial Intelligence
- Credit Policy
- Lending
- Mortgage Brokers
- MCP
- Financial Services
- Australia
website: https://creditpolicy.ai/
---
