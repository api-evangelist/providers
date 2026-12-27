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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for BizPlanner's AI‑powered financial flight simulator. Documentation is available at the MCP page but no public machine‑readable contract was found.
  name: BizPlanner API
  slug: bizplanner-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/biz-planner-com/plans/biz-planner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biz-planner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/biz-planner-com/llms/biz-planner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biz-planner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/biz-planner-com/well-known/biz-planner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biz-planner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/biz-planner-com/hosts/biz-planner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biz-planner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/biz-planner-com/vendors/biz-planner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biz-planner-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://biz-planner.com/en/auth/login
- group: auth
  href: https://artifacts.apis.io/biz-planner-com/security/biz-planner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biz-planner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biz-planner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://biz-planner.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://biz-planner.com/en/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://biz-planner.com/en/
- group: company
  title: ''
  type: Blog
  url: https://biz-planner.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://biz-planner.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biz-planner.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biz-planner.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/biz-planner-com/terms/biz-planner-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biz-planner-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biz-planner-com/privacy/biz-planner-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biz-planner-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biz-planner-com/eligibility/biz-planner-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biz-planner-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biz-planner-com/ai-preferences/biz-planner-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biz-planner-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biz-planner-com/data-license/biz-planner-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biz-planner-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.biz-planner.com/openapi.json
  - status: 404
    url: https://biz-planner.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BizPlanner provides an AI‑powered financial flight simulator for entrepreneurs, allowing users to input their business numbers and instantly see cash‑flow projections, break‑even analysis, and funding requirements. The platform offers free plan creation without signup, detailed reports for banks or investors, and a suite of tools to test viability before committing resources. It aims to give clear financial clarity, helping founders pivot or proceed with confidence.
image: https://biz-planner.com/og-image-en.png
layout: provider
modified: '2026-11-02'
name: BizPlanner
nav: Providers
network: true
overview: 'BizPlanner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Simulation, Entrepreneurship, and Software-as-a-Service.


  BizPlanner''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: BizPlanner Plans Pricing
  plan_count: 7
  slug: biz-planner-com-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 27.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 26.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BizPlanner Domain Security
  slug: biz-planner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biz-planner-com
tags:
- Finance
- Artificial Intelligence
- Simulation
- Entrepreneurship
- Software-as-a-Service
website: https://biz-planner.com/
---
