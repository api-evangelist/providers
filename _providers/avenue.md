---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Avenue does not publish a public API; the only developer-facing surface documented is inbound and outbound webhooks.
  name: Avenue API
  slug: avenue-api
artifact_total: 5
asyncapis:
- description: ''
  name: Avenue Webhooks
  slug: avenue-webhooks
common:
- group: other
  href: https://artifacts.apis.io/avenue/hosts/avenue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avenue-hosts.yml
- group: build
  href: https://artifacts.apis.io/avenue/integrations/avenue-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/avenue-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/avenue/security/avenue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avenue-domain-security.yml
- group: design
  href: https://artifacts.apis.io/avenue/lifecycle/avenue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avenue-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avenue/asyncapi/avenue-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/avenue-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/avenue/plans/avenue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avenue-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avenue/rate-limits/avenue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avenue-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Avenue-Alerting
- group: company
  title: ''
  type: Website
  url: https://avenue.app/
- group: company
  title: ''
  type: Blog
  url: https://avenue.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://avenue.app/pricing
- group: build
  title: ''
  type: Integrations
  url: https://avenue.app/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avenue.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avenue.app/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/avenue/terms/avenue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avenue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avenue/privacy/avenue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avenue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avenue/eligibility/avenue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avenue-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avenue/ai-preferences/avenue-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avenue-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avenue/data-license/avenue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avenue-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Avenue was acquired by Clay in January 2025 and the product is gone — the application host app.useavenue.com, which the live site's "Log in" button still points at, returns HTTP 404 "Application not found" from Railway on every path, and the Intercom help center at docs.useavenue.com returns HTTP 403 (Cloudflare error 1014), leaving only a frozen Framer marketing site footered "© 2024 Avenue".
  evidence:
  - status: 404
    url: https://app.useavenue.com/signin
  - status: 403
    url: https://docs.useavenue.com/
  - status: 404
    url: https://avenue.app/openapi.json
  - status: 404
    url: https://avenue.app/.well-known/agent-card.json
  - status: 200
    url: https://avenue.app/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Avenue is an operations observability and workflow-automation platform that helps operations, RevOps, and support teams detect problems and act on them in real time. It connects to the tools and databases a business already runs on (Postgres, Google Sheets, Salesforce, Zendesk, Slack, Linear, Asana, Notion), watches for issues using custom rules and thresholds, and routes alerts into a shared task queue where teams triage and resolve them. A drag-and-drop playbook builder and an operational AI copilot automate routine responses, while metrics track resolution over time. Avenue is used by operations leaders at marketplaces, fintech, and healthcare companies. It was founded in 2021 by Justin Bleuel and Jeff Barg, and was backed by Y Combinator, Slack Fund, Accel, Flexport, Lachy Groom, and Elad Gil. Avenue was acquired by Clay in January 2025 and the product has since been wound down: the marketing site at avenue.app is still served but frozen at "© 2024 Avenue", the application
  host app.useavenue.com returns HTTP 404 "Application not found", and the Intercom help center at docs.useavenue.com returns HTTP 403. Avenue never published a public API, OpenAPI specification, SDK, MCP server, or agent card; the only developer- facing surface it documented was inbound and outbound webhooks.'
image: https://framerusercontent.com/images/P7bVoSUqmRbIfCE0DPeHoRKwyA.png
layout: provider
modified: '2026-08-14'
name: Avenue
nav: Providers
network: true
overview: 'Avenue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Observability, Workflow Automation, and Alerting.


  The Avenue catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Avenue''s developer surface includes engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Avenue Plans Pricing
  plan_count: 2
  slug: avenue-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Avenue Rate Limits
  slug: avenue-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avenue/avenue-2026-07-25T201920.png
security:
- kind: domain-security
  name: Avenue Domain Security
  slug: avenue-domain-security
  summary_line: TLSv1.3 · HSTS
slug: avenue
tags:
- Company
- Cloud Saas
- Observability
- Workflow Automation
- Alerting
- Revenue Operations
- Task Queue
- Defunct
- Automation
- Software-as-a-Service
website: https://avenue.app/
---
