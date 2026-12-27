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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arivalbank provides digital banking services; API details are not publicly documented.
  name: Arivalbank API
  slug: arivalbank-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/arivalbank/llms/arivalbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arivalbank-llms.txt
- group: agent
  href: https://artifacts.apis.io/arivalbank/mcp/arivalbank-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arivalbank-mcp.yml
- group: other
  href: https://artifacts.apis.io/arivalbank/hosts/arivalbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arivalbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/arivalbank/vendors/arivalbank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arivalbank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arival.com/document/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://arival.com/user-guide/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arival.com/document/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://arival.com/faq/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://developers.arival.com/
- group: auth
  href: https://artifacts.apis.io/arivalbank/security/arivalbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arivalbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arival.com
- group: commercial
  href: https://artifacts.apis.io/arivalbank/terms/arivalbank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arivalbank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arivalbank/privacy/arivalbank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arivalbank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arivalbank/eligibility/arivalbank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arivalbank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arivalbank/data-license/arivalbank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arivalbank-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://status.arival.com/mcp
  - status: 403
    url: https://app.arival.com/mcp
  - status: 403
    url: https://developers.arival.com/mcp
  - status: 403
    url: https://equityzen.com/company/arivalbank
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Arivalbank is a digital banking platform offering global financial services for businesses and startups. It provides multi-currency accounts, stablecoin solutions, and card issuance, enabling users to manage personal and corporate finances worldwide. Licensed in Puerto Rico, Arival Bank operates internationally with a focus on seamless cross-border transactions and modern banking experiences.
image: https://arival.com/_gatsby/file/a7a4555ab04c405ae4cf299b99b69c2c/og-image_eng.png?u=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fark6fr17%2Fproduction%2F8bebeaa1427f46010fcaf6e3f916dc07ea940994-4800x2520.png
layout: provider
mcp_servers:
- description: Remote MCP server at status.arival.com; 193 tools listed.
  name: Arivalbank MCP Server
  slug: arivalbank-mcp-yml
modified: '2026-09-26'
name: Arivalbank
nav: Providers
network: true
overview: 'Arivalbank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Banking, Digital Banking, Global Payments, and Stablecoins.


  Arivalbank''s developer surface includes pricing, documentation, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 15.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arivalbank/arivalbank-2026-10-11T100311.png
security:
- kind: domain-security
  name: Arivalbank Domain Security
  slug: arivalbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arivalbank
tags:
- Fintech
- Banking
- Digital Banking
- Global Payments
- Stablecoins
website: https://arival.com
---
