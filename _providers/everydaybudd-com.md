---
access_model:
  confidence: low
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
    auth_clarity: false
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/everydaybudd-com/llms/everydaybudd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everydaybudd-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/everydaybudd-com/mcp/everydaybudd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everydaybudd-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/everydaybudd-com/hosts/everydaybudd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everydaybudd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/everydaybudd-com/vendors/everydaybudd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everydaybudd-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.everydaybudd.com/tools/business-startup-finance/pricing-markup-vs-margin
- group: start
  title: ''
  type: Login
  url: https://www.everydaybudd.com/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waqarkaleemkhan
- group: auth
  href: https://artifacts.apis.io/everydaybudd-com/security/everydaybudd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everydaybudd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everydaybudd.com/
- group: company
  title: ''
  type: Blog
  url: https://www.everydaybudd.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.everydaybudd.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everydaybudd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everydaybudd.com/privacy
- group: commercial
  href: https://artifacts.apis.io/everydaybudd-com/terms/everydaybudd-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everydaybudd-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everydaybudd-com/privacy/everydaybudd-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everydaybudd-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everydaybudd-com/eligibility/everydaybudd-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everydaybudd-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everydaybudd-com/ai-preferences/everydaybudd-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everydaybudd-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everydaybudd-com/data-license/everydaybudd-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everydaybudd-com-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: No machine-readable API specification (OpenAPI/AsyncAPI/GraphQL) was found despite probing common spec URLs on the provider's hosts.
  evidence:
  - status: 404
    url: https://www.everydaybudd.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EverydayBudd is a free financial and educational calculator and decision‑engine website offering over 380 tools for finance, math, science, health and land. Users can compute U.S. federal and state taxes, take‑home pay, loan amortization, retirement contributions, and other personal‑finance scenarios. Each result transparently shows the inputs, assumptions and data sources behind the calculation, helping people make informed financial decisions.
image: https://www.everydaybudd.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.everydaybudd.com.
  name: EverydayBudd MCP Server
  slug: everydaybudd-com-mcp-yml
modified: '2026-11-07'
name: EverydayBudd
nav: Providers
network: true
overview: 'EverydayBudd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Calculator, Education, Personal Finance, and Tools.


  EverydayBudd''s developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: EverydayBudd Plans Pricing
  plan_count: 0
  slug: everydaybudd-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: EverydayBudd Rate Limits
  slug: everydaybudd-com-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 28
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EverydayBudd Authentication
  slug: everydaybudd-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EverydayBudd Domain Security
  slug: everydaybudd-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: everydaybudd-com
tags:
- Finance
- Calculator
- Education
- Personal Finance
- Tools
website: https://everydaybudd.com/
---
