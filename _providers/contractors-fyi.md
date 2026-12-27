---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Keyless remote MCP server documented at https://contractors.fyi/ai/ that answers from public permit records: list_coverage, find_contractors, project_cost, permit_timeline and related tools for ranked'
  name: contractors.fyi MCP Server
  slug: contractors-fyi-mcp-server
- description: Keyless public JSON files, one per city and kind of work (for example https://contractors.fyi/roofing.json, https://contractors.fyi/san-francisco/solar.json), linked as "Data:" from each listing in ll
  name: contractors.fyi City Data (JSON)
  slug: contractors-fyi-city-data
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/contractors-fyi/conventions/contractors-fyi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contractors-fyi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/contractors-fyi/authentication/contractors-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contractors-fyi-authentication.yml
- group: agent
  href: https://artifacts.apis.io/contractors-fyi/llms/contractors-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contractors-fyi-llms.txt
- group: agent
  href: https://artifacts.apis.io/contractors-fyi/mcp/contractors-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contractors-fyi-mcp.yml
- group: other
  href: https://artifacts.apis.io/contractors-fyi/hosts/contractors-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contractors-fyi-hosts.yml
- group: build
  href: https://artifacts.apis.io/contractors-fyi/integrations/contractors-fyi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/contractors-fyi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contractors-fyi/vendors/contractors-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contractors-fyi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contractors-fyi/security/contractors-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contractors-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contractors.fyi/
- group: docs
  title: ''
  type: Documentation
  url: https://contractors.fyi/ai/
- group: agent
  title: ''
  type: LLMs
  url: https://contractors.fyi/llms.txt
- group: company
  title: ''
  type: About
  url: https://contractors.fyi/about
- group: start
  title: ''
  type: Login
  url: https://contractors.fyi/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contractors.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contractors.fyi/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@contractors.fyi
- group: commercial
  href: https://artifacts.apis.io/contractors-fyi/terms/contractors-fyi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contractors-fyi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contractors-fyi/privacy/contractors-fyi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contractors-fyi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contractors-fyi/eligibility/contractors-fyi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contractors-fyi-eligibility.yml
created: '2026-11-04'
description: contractors.fyi ranks US contractors in 44 cities by the jobs on their city permit record, by kind of work, ranking only contractors whose license is in good standing where the city or state publishes a license list. Homeowners can plan a project, check a contractor or a roofing quote, and request quotes passed to up to 3 contractors. Founded by former Amazon and Generac employees, it also publishes per-city JSON data, an llms.txt index and a keyless remote MCP server at https://contractors.fyi/mcp exposing ranked contractors, permit costs and timelines, and solar and generator sizing.
image: https://contractors.fyi/home/assets/adu.webp
layout: provider
mcp_servers:
- description: Remote MCP server at contractors.fyi over streamable HTTP; 8 tools listed.
  name: contractors.fyi MCP Server
  slug: contractors-fyi
modified: '2026-11-04'
name: contractors.fyi
nav: Providers
network: true
overview: 'contractors.fyi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contractors, Home Improvement, Building Permits, and Public Records.


  contractors.fyi''s developer surface includes authentication, documentation, support, and 16 more developer resources.'
plans:
- name: contractors.fyi Plans Pricing
  plan_count: 0
  slug: contractors-fyi-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: contractors.fyi Rate Limits
  slug: contractors-fyi-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: first-party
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
security:
- kind: authentication
  name: contractors.fyi Authentication
  slug: contractors-fyi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: contractors.fyi Domain Security
  slug: contractors-fyi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: contractors-fyi
tags:
- Company
- Contractors
- Home Improvement
- Building Permits
- Public Records
- MCP
- Real Estate
website: https://contractors.fyi/
---
