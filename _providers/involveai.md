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
  - '{''url'': ''https://www.involve.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.jeeva.ai/ — a different registrable domain (involve.ai -> jeeva.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/involveai/plans/involveai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/involveai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/involveai/rate-limits/involveai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/involveai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/involveai/security/involveai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/involveai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.involve.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://city.involve.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://city.involve.ai/knowledge-base
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/involveai
- group: operate
  title: ''
  type: Support
  url: https://city.involve.ai/help-and-tech-support-40
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Involve-AI
- group: design
  href: https://artifacts.apis.io/involveai/lifecycle/involveai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/involveai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/involveai/llms/involveai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/involveai-llms.txt
coverage:
  checked: '2026-08-13'
  detail: Involve.AI was renamed into Jeeva AI and its product surface decommissioned — app.involve.ai is NXDOMAIN, api.involve.ai answers Cloudflare 530 with no origin behind it, and www.involve.ai answers 522 on every path except the root, which is a redirect rule pointing at www.jeeva.ai.
  evidence:
  - status: 530
    url: https://api.involve.ai/
  - status: 522
    url: https://www.involve.ai/pricing
  - status: 301
    url: https://www.involve.ai/
  - status: 404
    url: https://city.involve.ai/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/involve-ai
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Involve.AI was an AI-driven customer intelligence platform for customer success and revenue teams. It unified data from CRM, support, product-usage, and billing systems to calculate customer health scores and power an Early Warning System that predicted churn and surfaced renewal and upsell opportunities, with a 9Factor model scoring qualitative and quantitative signals. Founded as a Techstars-backed startup, Involve.AI was renamed into Jeeva.ai rather than shut down — the GitHub organization login is still Involve-AI while its display name is now Jeeva AI, and involve.ai redirects to jeeva.ai. The product surface is retired: app.involve.ai no longer resolves, the involve.ai web origin answers Cloudflare 522 on every path but the root redirect, and api.involve.ai answers 530 with no origin behind it. Only the customer knowledge base at city.involve.ai survives. Involve.AI never published a developer API — it took admin-granted read access into a customer''s source systems (Salesforce,
  Zendesk, Snowflake, Azure SQL, Pendo) through a no-code Data Mapping tool and returned health scores through configured write-backs into the system of action — so this profile documents company identity and a retirement record rather than an API surface.'
image: https://uploads-us-west-2.insided.com/involve-en/attachment/70ee02e8-dba6-4699-b6ec-894a6c75b81a.png
layout: provider
modified: '2026-08-13'
name: Involve.AI
nav: Providers
network: true
overview: 'Involve.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Intelligence, Customer Success, Customer Health Score, and Churn Prediction.


  Involve.AI''s developer surface includes documentation, support, and 9 more developer resources.'
plans:
- name: Involve.AI Plans Pricing
  plan_count: 0
  slug: involveai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Involve.AI Rate Limits
  slug: involveai-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 8.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/involveai/involveai-2026-07-25T222808.png
security:
- kind: domain-security
  name: Involve.AI Domain Security
  slug: involveai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: involveai
tags:
- Company
- Customer Intelligence
- Customer Success
- Customer Health Score
- Churn Prediction
- Artificial Intelligence
- Software-as-a-Service
- Revenue Operations
website: https://www.involve.ai/
---
