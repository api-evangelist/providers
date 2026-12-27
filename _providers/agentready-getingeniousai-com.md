---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AgentReady Agentic Access
  operation_count: 3
  slug: agentready-getingeniousai-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://agentready.getingeniousai.com
  baseurl_source: declared
  description: 'The AgentReady API lets an Ingenious AI customer create store readiness scans that check whether an e-commerce catalog is accessible and accurate for AI shopping agents, list the scans made under its '
  name: AgentReady API
  slug: agentready-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/agentready-getingeniousai-com/agentic-access/agentready-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentready-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/agentready-getingeniousai-com/plans/agentready-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentready-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentready-getingeniousai-com/rules/agentready-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentready-getingeniousai-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/agentready-getingeniousai-com/authentication/agentready-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentready-getingeniousai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentready-getingeniousai-com/errors/agentready-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentready-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentready-getingeniousai-com/conformance/agentready-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentready-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentready-getingeniousai-com/llms/agentready-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentready-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentready-getingeniousai-com/well-known/agentready-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentready-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/agentready-getingeniousai-com/well-known/agentready-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentready-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/agentready-getingeniousai-com/well-known/agentready-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentready-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentready-getingeniousai-com/hosts/agentready-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentready-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentready-getingeniousai-com/vendors/agentready-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentready-getingeniousai-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://console.getingeniousai.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://agentready.getingeniousai.com/guides/agency-onboarding-a-client-store
- group: auth
  href: https://artifacts.apis.io/agentready-getingeniousai-com/security/agentready-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentready-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentready.getingeniousai.com
- group: operate
  title: ''
  type: Support
  url: https://agentready.getingeniousai.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://agentready.getingeniousai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentready.getingeniousai.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://agentready.getingeniousai.com/guides
created: '2026-11-17'
description: AgentReady provides automated readiness scans for e‑commerce platforms such as WooCommerce and WordPress, evaluating catalog access, data hygiene, and price accuracy to determine suitability for AI shopping agents. The free scan generates a detailed report, while paid plans add continuous monitoring, alerts for misrepresentations, and deeper analysis to help merchants keep their stores compliant with emerging AI agent requirements.
image: https://agentready.getingeniousai.com/static/hub-master.jpg
layout: provider
modified: '2026-12-04'
name: AgentReady
nav: Providers
network: true
overview: 'AgentReady publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, E-Commerce, Store, and Catalog.


  The AgentReady catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentReady''s developer surface includes authentication, getting-started guide, support, pricing, documentation, and 15 more developer resources.'
plans:
- name: AgentReady Plans Pricing
  plan_count: 2
  slug: agentready-getingeniousai-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: AgentReady API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: agentready-getingeniousai-com-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 51.4
    developer_ergonomics: 37.2
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentready-getingeniousai-com/agentready-getingeniousai-com-2026-12-08T091816.png
security:
- kind: authentication
  name: AgentReady Authentication
  slug: agentready-getingeniousai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AgentReady Domain Security
  slug: agentready-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentready-getingeniousai-com
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Store
- Catalog
website: https://agentready.getingeniousai.com
---
