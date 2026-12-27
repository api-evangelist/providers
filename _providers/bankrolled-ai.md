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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Free MCP server providing deposit‑insurance limits. Endpoint: https://bankrolled.ai/mcp'
  name: Bankrolled AI MCP
  slug: bankrolled-ai-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/bankrolled-ai/llms/bankrolled-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankrolled-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/bankrolled-ai/mcp/bankrolled-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bankrolled-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bankrolled-ai/well-known/bankrolled-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bankrolled-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bankrolled-ai/hosts/bankrolled-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bankrolled-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bankrolled-ai/vendors/bankrolled-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bankrolled-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bankrolled-ai/security/bankrolled-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankrolled-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bankrolled.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://bankrolled.ai/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://bankrolled.ai/wp-json/bankrolled-ai/v1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bankrolled.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bankrolled.ai/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/Bankrolled/bankrolled-ai-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bankrolled
- group: commercial
  href: https://artifacts.apis.io/bankrolled-ai/terms/bankrolled-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankrolled-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankrolled-ai/privacy/bankrolled-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankrolled-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bankrolled-ai/eligibility/bankrolled-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bankrolled-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bankrolled-ai/ai-preferences/bankrolled-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bankrolled-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bankrolled-ai/data-license/bankrolled-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bankrolled-ai-data-license.yml
created: '2026-11-02'
description: Bankrolled.ai provides a free, regulator‑sourced API hub for AI agents to access deposit‑insurance limits, savings, retirement and related financial limits across multiple jurisdictions. It offers a Machine‑Callable Protocol (MCP) endpoint and a REST API that return up‑to‑date limits with citations to official regulator sources. The service is open, requires no API key, and includes tools for money‑fact queries, scheme lookups, cross‑border checks, and pricing lists. Documentation is available via llms.txt and a GitHub docs repository.
image: https://bankrolled.ai/wp-content/uploads/2026/08/cropped-mark-cropped-192x192.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at bankrolled.ai.
  name: Bankrolled.ai MCP Server
  slug: bankrolled-ai-mcp-yml
modified: '2026-11-02'
name: Bankrolled.ai
nav: Providers
network: true
overview: 'Bankrolled.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Deposit-Insurance, Agents, and Regulatory.


  Bankrolled.ai''s developer surface includes documentation, API reference, and 16 more developer resources.'
plans:
- name: Bankrolled.ai Plans Pricing
  plan_count: 0
  slug: bankrolled-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Bankrolled.ai Rate Limits
  slug: bankrolled-ai-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 16.6
      score: 7.2
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bankrolled.ai Authentication
  slug: bankrolled-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Bankrolled.ai Domain Security
  slug: bankrolled-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bankrolled-ai
tags:
- Finance
- Artificial Intelligence
- Deposit-Insurance
- Agents
- Regulatory
website: https://bankrolled.ai/
---
