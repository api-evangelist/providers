---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/recapped/rate-limits/recapped-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recapped-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.recapped.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.recapped.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.recapped.io
- group: start
  title: ''
  type: Login
  url: https://app.recapped.io
- group: operate
  title: ''
  type: Support
  url: mailto:help@recapped.io
- group: company
  title: ''
  type: Blog
  url: https://www.recapped.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recapped.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recapped.io/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.recapped.io/security
- group: auth
  href: https://artifacts.apis.io/recapped/security/recapped-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recapped-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recapped/security/recapped-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recapped-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/recapped/llms/recapped-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recapped-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Recapped
- group: commercial
  href: https://artifacts.apis.io/recapped/plans/recapped-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recapped-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recapped/lifecycle/recapped-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recapped-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recapped/data-model/recapped-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recapped-data-model.yml
- group: design
  href: https://artifacts.apis.io/recapped/conformance/recapped-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recapped-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/recapped/terms/recapped-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recapped-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recapped/privacy/recapped-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recapped-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recapped/compliance/recapped-compliance.yml
  title: ''
  type: Attestations
  url: compliance/recapped-compliance.yml
- group: other
  href: https://artifacts.apis.io/recapped/eligibility/recapped-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recapped-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/recapped/data-license/recapped-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recapped-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: RecappED shipped an end-user sales-room product with no developer program at all — api.recapped.io, docs.recapped.io and developer.recapped.io have no DNS record, /llms.txt and every /.well-known/ path 404 on www.recapped.io, and the company announced on 2026-07-31 that it is shutting down; the only machine-oriented document it publishes is the customer data-export schema in github.com/Recapped/customer-offboarding-docs.
  evidence:
  - status: 404
    url: https://www.recapped.io/llms.txt
  - status: 404
    url: https://www.recapped.io/openapi.json
  - status: 404
    url: https://www.recapped.io/.well-known/agent-card.json
  - status: 200
    url: https://raw.githubusercontent.com/Recapped/customer-offboarding-docs/main/README.md
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: RecappED (recapped.io) is an AI-powered digital sales room and customer onboarding platform for B2B revenue teams. It consolidates the buying and selling process into a single collaborative workspace with mutual action plans, deal management, buyer-engagement tracking, AI deal intelligence, an AI sales coach, and structured handoffs from sales to implementation. Integration with CRM and sales tooling is delivered through native connectors (Salesforce, HubSpot, Slack, Gong, Clari, Zoom) and Zapier rather than a public developer API; no OpenAPI, developer portal, or public REST reference is published. The platform announced it is shutting down on 2026-07-31 and is not accepting new customers; probed again on 2026-08-13 the site and application were still serving, with the shutdown banner on every page. The one machine-oriented document the company publishes is the schema of the customer offboarding data export, in the github.com/Recapped organization. Surfaced as a CRV portfolio
  company and enriched into the API Evangelist network.
image: https://cdn.prod.website-files.com/61af7c094ef4b24b1e3eda92/61dee2a765d386544289a873_Link%20preview%20image.jpg
layout: provider
modified: '2026-08-13'
name: RecappED
nav: Providers
network: true
overview: 'RecappED is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Sales Enablement, Digital Sales Room, and Customer Onboarding.


  RecappED''s developer surface includes pricing, signup flow, support, engineering blog, and 19 more developer resources.'
plans:
- name: RecappED Plans Pricing
  plan_count: 7
  slug: recapped-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: RecappED Rate Limits
  slug: recapped-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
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
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recapped/recapped-2026-09-02T153038.png
security:
- kind: domain-security
  name: RecappED Domain Security
  slug: recapped-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RecappED Trust Center
  slug: recapped-trust-center
  summary_line: SOC 2, GDPR
slug: recapped
tags:
- Company
- Sales
- Sales Enablement
- Digital Sales Room
- Customer Onboarding
- CRM
- Revenue Operations
- Defunct
website: https://www.recapped.io/
---
