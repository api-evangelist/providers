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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: Stratum Agentic Access
  operation_count: 32
  slug: stratumapis-com-agentic-access
  summary_line: 32 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Export Screening API.
  name: Export Screening API
  slug: export-screening-api
- description: Sanctions Screening API.
  name: Sanctions Screening API
  slug: sanctions-screening-api
- baseURL: https://api.stratumapis.com
  baseurl_source: declared
  description: The Suites API from Stratum — 2 operation(s) for suites.
  name: Stratum Suites API
  slug: stratumapis-com-suites-api
- baseURL: https://api.stratumapis.com
  baseurl_source: declared
  description: The Transactions API from Stratum — 20 operation(s) for transactions.
  name: Stratum Transactions API
  slug: stratumapis-com-transactions-api
- baseURL: https://api.stratumapis.com
  baseurl_source: declared
  description: The Webhooks API from Stratum — 3 operation(s) for webhooks.
  name: Stratum Webhooks API
  slug: stratumapis-com-webhooks-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/stratumapis-com/capabilities/stratumapis-com-capability-edges.yml
  title: Stratum Business Capability Map
  type: CapabilityMap
  url: capabilities/stratumapis-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stratumapis-com/agentic-access/stratumapis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stratumapis-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stratumapis-com/rate-limits/stratumapis-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stratumapis-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stratumapis-com/plans/stratumapis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stratumapis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stratumapis-com/rules/stratumapis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stratumapis-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/stratumapis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stratumapis-com/errors/stratumapis-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stratumapis-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stratumapis-com/conformance/stratumapis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stratumapis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stratumapis-com/llms/stratumapis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stratumapis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stratumapis-com/mcp/stratumapis-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stratumapis-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stratumapis-com/well-known/stratumapis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stratumapis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stratumapis-com/hosts/stratumapis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stratumapis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stratumapis-com/vendors/stratumapis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stratumapis-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stratumapis.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://stratumapis.com/status
- group: auth
  title: ''
  type: Security
  url: https://stratumapis.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stratumapis.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stratumapis.com/pricing
- group: start
  title: ''
  type: Login
  url: https://stratumapis.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://stratumapis.com/docs
- group: company
  title: ''
  type: Blog
  url: https://stratumapis.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://stratumapis.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/stratumapis-com/authentication/stratumapis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stratumapis-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stratumapis-com/security/stratumapis-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stratumapis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stratumapis-com/security/stratumapis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stratumapis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stratumapis.com/
created: '2026-11-25'
description: Stratum provides a comprehensive AML (Anti-Money Laundering) checking service for regulated UK firms, offering daily updated client registers that include ID, sanctions, PEP, and company checks. The platform delivers real-time monitoring and signed records to accountants and compliance teams, ensuring they stay informed of risk exposures. It aggregates data from multiple sources, watches for changes each morning, and presents the information via an API for seamless integration into internal compliance workflows.
layout: provider
mcp_servers:
- description: Remote MCP server at stratumapis.com.
  name: Stratum MCP Server
  slug: stratumapis-com-mcp-yml
modified: '2026-11-25'
name: Stratum
nav: Providers
network: true
overview: 'Stratum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Suites API, Transactions API, Webhooks API, and 2 more. Tagged areas include Company, AML, Compliance, United Kingdom, and Finance.


  The Stratum catalog on APIs.io includes 1 Spectral governance ruleset.


  Stratum''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 21 more developer resources.'
plans:
- name: Stratum Plans Pricing
  plan_count: 4
  slug: stratumapis-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Stratum Rate Limits
  slug: stratumapis-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Stratum API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 8
  slug: stratumapis-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 32.0
    discoverability: 81.7
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stratum Authentication
  slug: stratumapis-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stratum Domain Security
  slug: stratumapis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stratum Vulnerability Disclosure
  slug: stratumapis-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: stratumapis-com-run-transaction
  slug: stratumapis-com-run-transaction
  url: https://artifacts.apis.io/stratumapis-com/skills/stratumapis-com-run-transaction.md
slug: stratumapis-com
tags:
- Company
- AML
- Compliance
- United Kingdom
- Finance
website: https://stratumapis.com/
---
