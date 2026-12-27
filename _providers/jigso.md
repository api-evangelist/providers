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
api_count: 1
apis:
- description: REST API that exposes the Jigso platform in code - query all organizational data with simple REST calls, embed insights into dashboards, chatbots, and internal applications, and trigger scheduled or e
  name: Jigso API
  slug: jigso-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/jigso/rate-limits/jigso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jigso-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/jigso/security/jigso-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jigso-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jigso/security/jigso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jigso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jigso.io
- group: build
  title: ''
  type: Integrations
  url: https://www.jigso.io/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.jigso.io/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@jigso.io
- group: start
  title: ''
  type: Login
  url: https://app.jigso.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jigso.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jigso.io/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.jigso.io/security-portal
- group: design
  href: https://artifacts.apis.io/jigso/conformance/jigso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jigso-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jigso/llms/jigso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jigso-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jigso/plans/jigso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jigso-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jigso/lifecycle/jigso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jigso-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/jigso/terms/jigso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jigso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jigso/privacy/jigso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jigso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jigso/compliance/jigso-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jigso-compliance.yml
- group: other
  href: https://artifacts.apis.io/jigso/eligibility/jigso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jigso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jigso/ai-preferences/jigso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jigso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jigso/data-license/jigso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jigso-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Jigso markets both a REST API and an enterprise MCP platform as top-level products, but neither has a developer portal, a reference, or a published endpoint - both pages end at "Book a Demo", docs.jigso.io and developer.jigso.io do not resolve, and the live API host api.jigso.io answers every path, including "/", with {"error": {"type": "Unauthorized", "message": "Authorization header required"}}.'
  evidence:
  - status: 200
    url: https://www.jigso.io/jigso-api
  - status: 401
    url: https://api.jigso.io/openapi.json
  - status: 200
    url: https://www.jigso.io/mcp-for-enterprise
  - status: 404
    url: https://www.jigso.io/pricing
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Jigso is a proactive AI operating system for enterprises that synthesizes data from across a company's business applications - CRM, support, communication, and data warehouses - into a unified, always-on intelligence layer. Rather than reactive search, Jigso continuously monitors connected systems to surface deal risks, churn signals, and action items, and grounds every answer in verifiable business data to avoid hallucination. It exposes this capability through a REST API for embedding insights into workflows, dashboards, and internal tools, and through an enterprise MCP (Model Context Protocol) platform that lets AI assistants such as ChatGPT and Claude securely query internal systems with permission-aware access. Jigso integrates with Salesforce, HubSpot, Slack, Gmail, Google Drive, Jira, Zendesk, Snowflake, BigQuery, and more, and is SOC 2 Type II certified and GDPR compliant. Jigso is backed by General Catalyst.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jigso.png
layout: provider
modified: '2026-07-19'
name: Jigso
nav: Providers
network: true
overview: 'Jigso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Business Intelligence, and Revenue Operations.


  Jigso''s developer surface includes engineering blog, support, and 19 more developer resources.'
plans:
- name: Jigso Plans Pricing
  plan_count: 0
  slug: jigso-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Jigso Rate Limits
  slug: jigso-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 22.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jigso/jigso-2026-07-25T223148.png
security:
- kind: domain-security
  name: Jigso Domain Security
  slug: jigso-domain-security
  summary_line: DNSSEC · DMARC
- kind: trust-center
  name: Jigso Trust Center
  slug: jigso-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: jigso
tags:
- Company
- Artificial Intelligence
- Enterprise
- Business Intelligence
- Revenue Operations
- MCP
- Agents
- Data Integration
- Customer Success
- Sales
website: https://www.jigso.io
---
