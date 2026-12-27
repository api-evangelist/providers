---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Chain of Title services.
  name: Chain of Title API
  slug: chain-of-title-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/chainoftitle-org/plans/chainoftitle-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chainoftitle-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chainoftitle-org/llms/chainoftitle-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainoftitle-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/chainoftitle-org/mcp/chainoftitle-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chainoftitle-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/chainoftitle-org/hosts/chainoftitle-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chainoftitle-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/chainoftitle-org/vendors/chainoftitle-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chainoftitle-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chainoftitle-org/security/chainoftitle-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainoftitle-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chainoftitle.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://chainoftitle.org/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chainoftitle.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chainoftitle.org/privacy
- group: commercial
  href: https://artifacts.apis.io/chainoftitle-org/terms/chainoftitle-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chainoftitle-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chainoftitle-org/privacy/chainoftitle-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chainoftitle-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chainoftitle-org/eligibility/chainoftitle-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chainoftitle-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chainoftitle-org/data-license/chainoftitle-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chainoftitle-org-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found despite accessible API documentation page.
  evidence:
  - status: 200
    url: https://chainoftitle.org/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Chain of Title provides launch-time provenance for Solana tokens, recording over three million token launches from creation transactions. It offers an API to retrieve detailed launch records, including claimed metadata, transaction data, and on-chain documents. The service also includes brand protection alerts and detailed provenance reports for token launches, supporting developers and brands in blockchain forensics and token verification.
image: https://chainoftitle.org/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at chainoftitle.org.
  name: Chain of Title MCP Server
  slug: chainoftitle-org-mcp-yml
modified: '2026-11-03'
name: Chain of Title
nav: Providers
network: true
overview: 'Chain of Title is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Solana, Tokens, Provenance, and Company.


  Chain of Title''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Chain of Title Plans Pricing
  plan_count: 5
  slug: chainoftitle-org-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chainoftitle-org/chainoftitle-org-2026-12-08T195755.png
security:
- kind: domain-security
  name: Chain of Title Domain Security
  slug: chainoftitle-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chainoftitle-org
tags:
- Blockchain
- Solana
- Tokens
- Provenance
- Company
website: https://chainoftitle.org/
---
