---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reform's public integration surface. It is not a REST management API — no endpoint exists to create, read or update forms and submissions. What Reform publishes is the hosted form host (forms.reform.a
  name: Reform Forms
  slug: reform-forms
artifact_total: 10
asyncapis:
- description: ''
  name: Reform Webhooks
  slug: reform-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/reform/security/reform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reform.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reform.app/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.reform.app/
- group: operate
  title: ''
  type: Support
  url: https://docs.reform.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reform.app/article/49-building-your-first-form
- group: company
  title: ''
  type: Blog
  url: https://www.reform.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reform.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.reform.app/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.reform.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reform.app/legal/terms-of-service
- group: other
  title: ''
  type: Features
  url: https://www.reform.app/features
- group: other
  title: ''
  type: Templates
  url: https://www.reform.app/templates
- group: build
  title: ''
  type: Integrations
  url: https://www.reform.app/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reformapp
- group: other
  title: ''
  type: X
  url: https://x.com/heyreform
- group: agent
  href: https://artifacts.apis.io/reform/llms/reform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reform-llms.txt
- group: design
  href: https://artifacts.apis.io/reform/asyncapi/reform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reform-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reform/components/reform-components.yml
  title: ''
  type: Components
  url: components/reform-components.yml
- group: build
  href: https://artifacts.apis.io/reform/packages/reform-packages.yml
  title: ''
  type: Packages
  url: packages/reform-packages.yml
- group: design
  href: https://artifacts.apis.io/reform/conventions/reform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reform-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reform/authentication/reform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reform-authentication.yml
- group: design
  href: https://artifacts.apis.io/reform/data-model/reform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reform-data-model.yml
- group: design
  href: https://artifacts.apis.io/reform/conformance/reform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reform-conformance.yml
- group: design
  href: https://artifacts.apis.io/reform/lifecycle/reform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reform-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/reform/security/reform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reform-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reform/security/reform-trust-center.yml
  title: ''
  type: Compliance
  url: security/reform-trust-center.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/reform/refs/heads/main/plans/reform-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/reform/refs/heads/main/rate-limits/reform-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/reform/refs/heads/main/finops/reform-finops.yml
- group: other
  href: https://artifacts.apis.io/reform/compliance/reform-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reform-compliance.yml
created: '2026-06-13'
description: Reform is a conversion-focused, no-code form builder for B2B and SaaS teams, acquired by conversion-rate-optimization agency FunnelEnvy. It builds multi-step forms with conditional logic, lead qualification and enrichment, and syncs submissions to CRMs and marketing platforms. Reform publishes no REST API, SDK or OpenAPI definition; its integration surface is three published pieces — a signed outbound webhook (form.submitted, HMAC-SHA256), a CDN-hosted browser embed loader with a parent-page event API, and a headless mode that posts your own HTML form to Reform using answers[block-id] field naming.
finops:
- has_sources: true
  method: derived
  name: Reform Finops
  primary_unit: subscription
  service_category: ''
  slug: reform-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reform.png
jsonld:
- class_count: 16
  name: Reform Context
  property_count: 1
  slug: reform-context
layout: provider
modified: '2026-08-14'
name: Reform
nav: Providers
network: true
overview: 'Reform is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Forms, Form Builder, Lead Generation, Headless Forms, and Webhook.


  The Reform catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 JSON-LD context.


  Reform''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: Reform Plans Pricing
  plan_count: 7
  slug: reform-plans-pricing
- name: Reform Price Estimates
  plan_count: 0
  slug: reform-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: Reform Rate Limits
  slug: reform-rate-limits
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 46.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.0
    catalog_earned_first_party: 12.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 49.4
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 46.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reform/reform-2026-06-20T192748.png
security:
- kind: authentication
  name: Reform Authentication
  slug: reform-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Reform Domain Security
  slug: reform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reform Trust Center
  slug: reform-trust-center
  summary_line: SOC 2, ISO 27001
slug: reform
tags:
- Forms
- Form Builder
- Lead Generation
- Headless Forms
- Webhook
- No-Code
- Integration
- CRM
- Conversion Rate Optimization
- Embeddable Components
website: https://www.reform.app/
---
