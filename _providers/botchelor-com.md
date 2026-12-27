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
  band: human-only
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Botchelor MCP API (JSON-RPC) discovered at /api/mcp.
  name: Botchelor MCP API
  slug: botchelor-mcp-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/botchelor-com/security/botchelor-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/botchelor-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/botchelor-com/llms/botchelor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botchelor-com-llms.txt
- group: build
  href: https://artifacts.apis.io/botchelor-com/mcp/botchelor-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/botchelor-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/botchelor-com/mcp/botchelor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/botchelor-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/botchelor-com/hosts/botchelor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/botchelor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/botchelor-com/vendors/botchelor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/botchelor-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://botchelor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://botchelor.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://botchelor.com/agents/pricing
- group: auth
  href: https://artifacts.apis.io/botchelor-com/security/botchelor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/botchelor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/botchelor-com/security/botchelor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botchelor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botchelor.com/
- group: commercial
  href: https://artifacts.apis.io/botchelor-com/terms/botchelor-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/botchelor-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/botchelor-com/privacy/botchelor-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botchelor-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/botchelor-com/eligibility/botchelor-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/botchelor-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/botchelor-com/ai-preferences/botchelor-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/botchelor-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/botchelor-com/data-license/botchelor-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/botchelor-com-data-license.yml
created: '2026-11-02'
description: 'botchelor-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://botchelor.com/opengraph-image?bd1fbdb709253edd
layout: provider
mcp_servers:
- description: Remote MCP server at botchelor.com.
  name: Botchelor MCP Server
  slug: botchelor-com-mcp-yml
modified: '2026-11-02'
name: Botchelor
nav: Providers
network: true
overview: 'Botchelor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Botchelor''s developer surface includes pricing and 16 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Botchelor Domain Security
  slug: botchelor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Botchelor Vulnerability Disclosure
  slug: botchelor-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: botchelor-com
tags:
- Company
website: https://botchelor.com/
---
