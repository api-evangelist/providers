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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read company profiles, discover available functions and send contact requests through agentready.ch.
  name: Agent Action API
  slug: agent-action-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/agentready-ch/plans/agentready-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentready-ch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentready-ch/conformance/agentready-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentready-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentready-ch/llms/agentready-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentready-ch-llms.txt
- group: build
  href: https://artifacts.apis.io/agentready-ch/mcp/agentready-ch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentready-ch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentready-ch/mcp/agentready-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentready-ch-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentready-ch/hosts/agentready-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentready-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentready-ch/vendors/agentready-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentready-ch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentready-ch/security/agentready-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentready-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentready.ch/
- group: start
  title: ''
  type: Login
  url: https://agentready.ch/login
- group: commercial
  title: ''
  type: Pricing
  url: https://agentready.ch/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentready.ch/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentready.ch/en/terms
- group: commercial
  href: https://artifacts.apis.io/agentready-ch/terms/agentready-ch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentready-ch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentready-ch/privacy/agentready-ch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentready-ch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentready-ch/eligibility/agentready-ch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentready-ch-eligibility.yml
created: '2026-11-01'
description: Agent-ready provides a Swiss directory of companies, making their information readable and contactable by AI agents like ChatGPT, Claude, and Perplexity. The platform structures business profiles so AI agents can understand offerings, sources, and contact details, offering analytics, managed implementation, and visibility audits for a subscription. It aims to improve AI visibility for SMEs in Switzerland, offering free verification calls and tiered pricing.
image: https://agentready.ch/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at agentready.ch.
  name: Agent-ready MCP Server
  slug: agentready-ch-mcp-yml
modified: '2026-11-01'
name: Agent-ready
nav: Providers
network: true
overview: 'Agent-ready is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Directory, Artificial Intelligence, Switzerland, and Software-as-a-Service.


  Agent-ready''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: Agent-ready Plans Pricing
  plan_count: 4
  slug: agentready-ch-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentready-ch/agentready-ch-2026-12-08T091818.png
security:
- kind: domain-security
  name: Agent-ready Domain Security
  slug: agentready-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: agentready-ch
tags:
- Company
- Directory
- Artificial Intelligence
- Switzerland
- Software-as-a-Service
website: https://agentready.ch/
---
