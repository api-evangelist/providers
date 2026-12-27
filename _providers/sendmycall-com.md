---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sendmycall.com
  baseurl_source: declared
  description: Countries and number areas, with monthly prices.
  name: SendMyCall Coverage API
  slug: sendmycall-com-coverage-api
- baseURL: https://sendmycall.com
  baseurl_source: declared
  description: Per-minute prices for outgoing calls and forwarding.
  name: SendMyCall Rates API
  slug: sendmycall-com-rates-api
- baseURL: https://sendmycall.com
  baseurl_source: declared
  description: The SendMyCall Public API API from SendMyCall — 1 operation(s) for sendmycall public api.
  name: SendMyCall SendMyCall Public API
  slug: sendmycall-com-sendmycall-public-api-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/sendmycall-com/capabilities/sendmycall-com-capability-edges.yml
  title: SendMyCall Business Capability Map
  type: CapabilityMap
  url: capabilities/sendmycall-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sendmycall-com/plans/sendmycall-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendmycall-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sendmycall-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendmycall-com/data-model/sendmycall-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendmycall-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sendmycall-com/authentication/sendmycall-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendmycall-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendmycall-com/errors/sendmycall-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendmycall-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/sendmycall-com/llms/sendmycall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendmycall-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendmycall-com/mcp/sendmycall-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendmycall-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendmycall-com/well-known/sendmycall-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendmycall-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendmycall-com/hosts/sendmycall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendmycall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendmycall-com/vendors/sendmycall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendmycall-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://sendmycall.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SendMyCall
- group: auth
  href: https://artifacts.apis.io/sendmycall-com/security/sendmycall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendmycall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendmycall.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sendmycall.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://sendmycall.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://sendmycall.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendmycall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendmycall.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://sendmycall.com/support
- group: company
  title: ''
  type: Blog
  url: https://sendmycall.com/blog
created: '2026-11-24'
description: SendMyCall provides affordable virtual phone numbers and cloud PBX solutions for businesses worldwide. Founded in 2007, it offers local, national, international and toll‑free numbers in over 90 countries, with features like call forwarding, voicemail‑to‑email, SIP support and a web‑based control panel. The service targets small to medium enterprises and professionals seeking cost‑effective telecommunications without long‑term contracts, delivering flat‑rate plans, pay‑per‑minute options and 24/7 support.
image: https://sendmycall.com/brand/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at sendmycall.com.
  name: SendMyCall MCP Server
  slug: sendmycall-com-mcp-yml
modified: '2026-11-24'
name: SendMyCall
nav: Providers
network: true
overview: 'SendMyCall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Coverage API, Rates API, and SendMyCall Public API. Tagged areas include Telecommunications, Virtual Phone Numbers, Cloud PBX, Business Communications, and Software-as-a-Service.


  SendMyCall''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 17 more developer resources.'
plans:
- name: SendMyCall Plans Pricing
  plan_count: 9
  slug: sendmycall-com-plans-pricing
random_paper: 32
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.09
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 56.7
    developer_ergonomics: 43.5
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SendMyCall Authentication
  slug: sendmycall-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SendMyCall Domain Security
  slug: sendmycall-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-data
  slug: sendmycall-com-get-data
  url: https://artifacts.apis.io/sendmycall-com/skills/sendmycall-com-get-data.md
slug: sendmycall-com
tags:
- Telecommunications
- Virtual Phone Numbers
- Cloud PBX
- Business Communications
- Software-as-a-Service
website: https://sendmycall.com/
---
