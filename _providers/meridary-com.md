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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Meridary Agentic Access
  operation_count: 17
  slug: meridary-com-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- baseURL: https://www.meridary.com
  baseurl_source: declared
  description: The Agent API from Meridary — 10 operation(s) for agent.
  name: Meridary Agent API
  slug: meridary-com-agent-api
- baseURL: https://www.meridary.com
  baseurl_source: declared
  description: The Calculators API from Meridary — 2 operation(s) for calculators.
  name: Meridary Calculators API
  slug: meridary-com-calculators-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/meridary-com/capabilities/meridary-com-capability-edges.yml
  title: Meridary Business Capability Map
  type: CapabilityMap
  url: capabilities/meridary-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/meridary-com/agentic-access/meridary-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meridary-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/meridary-com/plans/meridary-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meridary-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meridary-com/rules/meridary-com-rules.yml
  title: ''
  type: Spectral
  url: rules/meridary-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/meridary-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meridary-com/conventions/meridary-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/meridary-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/meridary-com/conventions/meridary-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meridary-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/meridary-com/errors/meridary-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meridary-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meridary-com/conformance/meridary-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meridary-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meridary-com/llms/meridary-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meridary-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/meridary-com/well-known/meridary-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meridary-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/meridary-com/hosts/meridary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meridary-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meridary-com/vendors/meridary-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meridary-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.meridary.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.meridary.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.meridary.com/developers/agents
- group: auth
  href: https://artifacts.apis.io/meridary-com/scopes/meridary-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meridary-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/meridary-com/authentication/meridary-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meridary-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meridary-com/security/meridary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meridary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meridary.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meridary.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meridary.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meridary.com/legal/terms
- group: company
  title: ''
  type: Blog
  url: https://www.meridary.com/blog
created: '2026-11-18'
description: Meridary provides a retirement planning platform that helps users forecast retirement age, savings, and spending. The service offers calculators, live demos, pricing plans, and personalized projections, requiring a paid subscription for full access. It aims to give confidence in retirement decisions through interactive tools and detailed financial modeling.
image: https://www.meridary.com/opengraph-image-pwu6ef?72d34bb91777a79d
layout: provider
modified: '2026-11-18'
name: Meridary
nav: Providers
network: true
overview: 'Meridary publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Calculators API. Tagged areas include Finance, Retirement, Planning, Calculator, and Software-as-a-Service.


  The Meridary catalog on APIs.io includes 1 Spectral governance ruleset.


  Meridary''s developer surface includes documentation, API reference, authentication, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Meridary Plans Pricing
  plan_count: 2
  slug: meridary-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Meridary API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: meridary-com-rules
scopes:
- name: Meridary Scopes
  scope_count: 7
  slug: meridary-com-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 52.9
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meridary-com/meridary-com-2026-12-08T230810.png
security:
- kind: authentication
  name: Meridary Authentication
  slug: meridary-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Meridary Domain Security
  slug: meridary-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meridary-com
tags:
- Finance
- Retirement
- Planning
- Calculator
- Software-as-a-Service
website: https://meridary.com/
---
