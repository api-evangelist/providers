---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: LoanGlass Agentic Access
  operation_count: 22
  slug: loanglass-com-agentic-access
  summary_line: 22 operations · 4 acting
api_count: 1
apis:
- description: Live US mortgage pricing and lender data via REST endpoints.
  name: LoanGlass Agent API
  slug: loanglass-agent-api
- baseURL: https://api.loanglass.com
  baseurl_source: declared
  description: The Checks API from LoanGlass, for checks.
  name: LoanGlass Checks API
  slug: loanglass-com-checks-api
- baseURL: https://api.loanglass.com
  baseurl_source: declared
  description: The Free API from LoanGlass, for free.
  name: LoanGlass Free API
  slug: loanglass-com-free-api
- baseURL: https://api.loanglass.com
  baseurl_source: declared
  description: The Home equity API from LoanGlass, for home equity.
  name: LoanGlass Home equity API
  slug: loanglass-com-home-equity-api
- baseURL: https://api.loanglass.com
  baseurl_source: declared
  description: The Lenders API from LoanGlass, for lenders.
  name: LoanGlass Lenders API
  slug: loanglass-com-lenders-api
- baseURL: https://api.loanglass.com
  baseurl_source: declared
  description: The Rates and offers API from LoanGlass, for rates and offers.
  name: LoanGlass Rates and offers API
  slug: loanglass-com-rates-and-offers-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/loanglass-com/agentic-access/loanglass-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loanglass-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/loanglass-com/plans/loanglass-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loanglass-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loanglass-com/rules/loanglass-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loanglass-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loanglass-com/json-ld/loanglass-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loanglass-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/loanglass-com/vocabulary/loanglass-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loanglass-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loanglass-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loanglass-com/data-model/loanglass-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loanglass-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/loanglass-com/changelog/loanglass-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loanglass-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/loanglass-com/authentication/loanglass-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loanglass-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/loanglass-com/errors/loanglass-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loanglass-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loanglass-com/conformance/loanglass-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loanglass-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loanglass-com/llms/loanglass-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loanglass-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/loanglass-com/mcp/loanglass-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loanglass-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loanglass-com/well-known/loanglass-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loanglass-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loanglass-com/hosts/loanglass-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loanglass-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loanglass.com/developers/api/endpoints/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.loanglass.com/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.loanglass.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.loanglass.com/developers/api/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.loanglass.com/developers/api
- group: auth
  href: https://artifacts.apis.io/loanglass-com/security/loanglass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loanglass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loanglass.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.loanglass.com/developers/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.loanglass.com/developers/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loanglass.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loanglass.com/terms-conditions/
created: '2026-12-23'
description: LoanGlass provides a free, no‑sign‑up service that aggregates today’s mortgage, HELOC and home‑loan rates from over 1,000 lenders, brokers, banks and credit unions across the United States. Users can compare offers, view lender track records, and request a quote or Loan Estimate directly through the platform. The API offers access to real‑time rate data, lender information, and quote verification, enabling developers to build mortgage‑related applications and services.
image: https://www.loanglass.com/images/social-card.png
jsonld:
- class_count: 4
  name: Loanglass Com Context
  property_count: 90
  slug: loanglass-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.loanglass.com.
  name: LoanGlass MCP Server
  slug: loanglass-com-mcp-yml
modified: '2026-12-23'
name: LoanGlass
nav: Providers
network: true
overview: 'LoanGlass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Checks API, Free API, Home equity API, and 3 more. Tagged areas include Company, Mortgage, Finance, Rates, and Real-Time.


  The LoanGlass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoanGlass'' developer surface includes changelog, authentication, pricing, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: LoanGlass Plans Pricing
  plan_count: 1
  slug: loanglass-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: LoanGlass API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: loanglass-com-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LoanGlass Authentication
  slug: loanglass-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LoanGlass Domain Security
  slug: loanglass-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: loanglass-com-checks
  slug: loanglass-com-checks
  url: https://artifacts.apis.io/loanglass-com/skills/loanglass-com-checks.md
slug: loanglass-com
tags:
- Company
- Mortgage
- Finance
- Rates
- Real-Time
website: https://www.loanglass.com
---
