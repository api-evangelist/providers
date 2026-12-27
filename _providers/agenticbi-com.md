---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for AgenticBI analytics and reporting.
  name: AgenticBI REST API
  slug: agenticbi-rest-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/agenticbi-com/authentication/agenticbi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agenticbi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agenticbi-com/errors/agenticbi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenticbi-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/agenticbi-com/llms/agenticbi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenticbi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/agenticbi-com/well-known/agenticbi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agenticbi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agenticbi-com/hosts/agenticbi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenticbi-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agenticbi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agenticbi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.agenticbi.com/plans
- group: docs
  title: ''
  type: Documentation
  url: https://app.agenticbi.com/docs/getting-started.html
- group: start
  title: ''
  type: GettingStarted
  url: https://app.agenticbi.com/docs/docs/getting-started.html
- group: auth
  href: https://artifacts.apis.io/agenticbi-com/security/agenticbi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenticbi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agenticbi.com/
- group: commercial
  href: https://artifacts.apis.io/agenticbi-com/terms/agenticbi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agenticbi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agenticbi-com/privacy/agenticbi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agenticbi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agenticbi-com/eligibility/agenticbi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agenticbi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agenticbi-com/ai-preferences/agenticbi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agenticbi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agenticbi-com/data-license/agenticbi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agenticbi-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: The public documentation pages describe the REST API but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other spec is published.
  evidence:
  - status: 200
    url: https://app.agenticbi.com/docs/rest-api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Agentic BI lets users ask a single natural‑language prompt and receive full analytics results, including charts, Slack alerts, and scheduled reports, without their data ever reaching OpenAI or Google. The platform runs on private AI models or lets users choose third‑party models, connects to any data source—SQL, NoSQL, REST APIs—without custom pipelines, and delivers answers in Slack, Teams, email, or via Claude, ChatGPT, Cursor, and other MCP clients. It offers a free trial and emphasizes data privacy and flexibility for businesses.
image: https://framerusercontent.com/assets/NQhYnzhZSWNyAe0N0Gd6Q1z048.png
layout: provider
modified: '2026-11-01'
name: Agentic BI
nav: Providers
network: true
overview: 'Agentic BI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Analytics, Business Intelligence, Automation, and Software-as-a-Service.


  Agentic BI''s developer surface includes authentication, pricing, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Agentic BI Plans Pricing
  plan_count: 0
  slug: agenticbi-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/agenticbi-com/agenticbi-com-2026-12-08T091700.png
security:
- kind: authentication
  name: Agentic BI Authentication
  slug: agenticbi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agentic BI Domain Security
  slug: agenticbi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agenticbi-com
tags:
- Artificial Intelligence
- Analytics
- Business Intelligence
- Automation
- Software-as-a-Service
website: https://www.agenticbi.com/
---
