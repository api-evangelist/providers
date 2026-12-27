---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    cli: three_quarters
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tiyaro/security/tiyaro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiyaro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiyaro.ai/
- group: company
  title: ''
  type: About
  url: https://www.tiyaro.ai/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.tiyaro.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiyaro.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiyaro.ai/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiyaro
- group: build
  href: https://artifacts.apis.io/tiyaro/packages/tiyaro-packages.yml
  title: ''
  type: Packages
  url: packages/tiyaro-packages.yml
- group: build
  href: https://artifacts.apis.io/tiyaro/packages/tiyaro-packages.yml
  title: ''
  type: SDKs
  url: packages/tiyaro-packages.yml
- group: build
  href: https://artifacts.apis.io/tiyaro/cli/tiyaro-cli.yml
  title: ''
  type: CLI
  url: cli/tiyaro-cli.yml
- group: design
  href: https://artifacts.apis.io/tiyaro/lifecycle/tiyaro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiyaro-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tiyaro/llms/tiyaro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiyaro-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tiyaro/plans/tiyaro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiyaro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiyaro/rate-limits/tiyaro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiyaro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiyaro/terms/tiyaro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiyaro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiyaro/privacy/tiyaro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiyaro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiyaro/eligibility/tiyaro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiyaro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tiyaro/data-license/tiyaro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiyaro-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Tiyaro retired its 2021-2022 developer platform without notice - api.tiyaro.ai, console.tiyaro.ai and docs.tiyaro.ai all return NXDOMAIN, so the live https://www.tiyaro.ai/docs/ page renders an empty iframe of the dead docs host, and the current DeepQuery product is sold entirely through a book-a-demo form with no developer surface.
  evidence:
  - status: 200
    url: https://www.tiyaro.ai/docs/
  - status: 0
    url: https://docs.tiyaro.ai/
  - status: 0
    url: https://api.tiyaro.ai/v1/ent
  - status: 0
    url: https://console.tiyaro.ai/
  - status: 200
    url: https://www.tiyaro.ai/.well-known/agent-card.json
  - status: 200
    url: https://pypi.org/pypi/tiyaro/json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Tiyaro is an enterprise AI company whose product, DeepQuery, replicates complete business processes as AI agents that can be described in plain English. Rather than rules engines or brittle integration workflows, DeepQuery uses LLMs combined with enterprise-specific product and customer data to identify a solution strategy and execute it across multiple steps using built-in tools. Its flagship application targets customer support and IT service desks - an "IT SuperAgent" trained on hundreds of third-party product procedures that recommends and executes resolution steps for incoming tickets - alongside revenue-operations and sales/marketing automation use cases. The company was founded by a team that previously built an edge software stack for hosting AI applications, and is backed by General Catalyst. Tiyaro goes to market as an enterprise product engaged through a book-a-demo motion rather than a self-serve developer API.
image: https://www.tiyaro.ai/icons/icon-512x512.png
layout: provider
modified: '2026-08-14'
name: Tiyaro
nav: Providers
network: true
overview: 'Tiyaro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and ITSM.


  Tiyaro''s developer surface includes engineering blog, CLI, and 16 more developer resources.'
plans:
- name: Tiyaro Plans Pricing
  plan_count: 0
  slug: tiyaro-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Tiyaro Rate Limits
  slug: tiyaro-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiyaro/tiyaro-2026-09-02T163826.png
security:
- kind: domain-security
  name: Tiyaro Domain Security
  slug: tiyaro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiyaro
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- ITSM
- Business Process Automation
- Enterprise Software
- LLM
- Revenue Operations
website: https://www.tiyaro.ai/
---
