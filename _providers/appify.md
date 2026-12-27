---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Appify platform's tenant-facing REST API. Appify's public pricing page lists "REST API access" among the standard capabilities included in a subscription. The API is served from the platform appli
  name: Appify Platform REST API
  slug: appify-platform-rest-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/appify/plans/appify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appify-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/appify/security/appify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appify.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.appify.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appify.com/privacy
- group: start
  title: ''
  type: Login
  url: https://login.appify.com
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/appify_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agentappify/
- group: other
  title: ''
  type: X
  url: https://x.com/agentappify
- group: agent
  href: https://artifacts.apis.io/appify/llms/appify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appify-llms.txt
- group: other
  href: https://artifacts.apis.io/appify/privacy/appify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appify-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Appify's pricing page sells "REST API access" as a standard subscription capability and the API route is live — https://login.appify.com/api/v1 answers 403 (Spring Security, empty body) while sibling paths answer 404 — but the reference is tenant-only, the site's Resources page renders "No resources yet", and the leftover Springfox Swagger UI at /swagger-ui.html has no reachable document (every /v2/api-docs, /v3/api-docs and /swagger-resources endpoint returns 404).
  evidence:
  - status: 403
    url: https://login.appify.com/api/v1
  - status: 200
    url: https://login.appify.com/swagger-ui.html
  - status: 404
    url: https://login.appify.com/v2/api-docs
  - status: 200
    url: https://www.appify.com/resources
  - status: 404
    url: https://www.appify.com/docs
  - status: 404
    url: https://www.appify.com/llms.txt
  - status: 404
    url: https://www.appify.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: Appify is an enterprise application platform that lets organizations build, extend, and migrate line-of-business software without traditional development. The company markets a model-driven, AI-native platform — apps are described in natural language and the platform generates the data model, UI, permissions, workflows, and analytics — plus an "Unshackle" AI agent that extends systems of record such as Salesforce, SAP, and Oracle, or replicates an existing SaaS application on Appify-owned infrastructure. Appify states 40+ enterprise integrations, 12+ industries in production, and 20M+ transactions processed, and its published pricing includes "REST API access" and "unlimited apps, objects, endpoints" as standard capabilities. No public developer portal, API reference, or machine-readable specification is published; the API surface sits behind the tenant login.
image: https://www.appify.com/favicon.ico
layout: provider
modified: '2026-08-06'
name: Appify
nav: Providers
network: true
overview: 'Appify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application Development, No-Code, Low-Code, and Enterprise Software.


  Appify''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Appify Plans Pricing
  plan_count: 2
  slug: appify-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appify/appify-2026-08-07T161502.png
security:
- kind: domain-security
  name: Appify Domain Security
  slug: appify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appify
tags:
- Company
- Application Development
- No-Code
- Low-Code
- Enterprise Software
- Workflow Automation
- Artificial Intelligence
- Integration
- Field Service Management
website: https://www.appify.com/
---
