---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Builder Prime's REST "Open API" — the tenant-scoped integration surface used to create leads and clients, and to read clients, employees, projects, appointments, appointment types and appointment resu
  name: Builder Prime Open API
  slug: builder-prime-open-api
artifact_total: 4
asyncapis:
- description: ''
  name: Builder Prime Webhooks
  slug: builder-prime-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/builder-prime/security/builder-prime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builder-prime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.builderprime.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.builderprime.com/blog/open-api-documentation
- group: operate
  title: ''
  type: Support
  url: https://help.builderprime.com/bp-knowledgebase
- group: company
  title: ''
  type: Blog
  url: https://www.builderprime.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.builderprime.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.builderprime.com/register
- group: start
  title: ''
  type: Login
  url: https://app.builderprime.com/admin/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.builderprime.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.builderprime.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Builder-Prime
- group: operate
  title: ''
  type: StatusPage
  url: https://builderprime.statuspage.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.builderprime.com/integrations
- group: design
  href: https://artifacts.apis.io/builder-prime/asyncapi/builder-prime-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/builder-prime-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/builder-prime/authentication/builder-prime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/builder-prime-authentication.yml
- group: design
  href: https://artifacts.apis.io/builder-prime/errors/builder-prime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/builder-prime-problem-types.yml
- group: design
  href: https://artifacts.apis.io/builder-prime/conventions/builder-prime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/builder-prime-conventions.yml
- group: design
  href: https://artifacts.apis.io/builder-prime/lifecycle/builder-prime-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/builder-prime-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/builder-prime/conformance/builder-prime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/builder-prime-conformance.yml
- group: build
  href: https://artifacts.apis.io/builder-prime/packages/builder-prime-packages.yml
  title: ''
  type: Packages
  url: packages/builder-prime-packages.yml
- group: agent
  href: https://artifacts.apis.io/builder-prime/llms/builder-prime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builder-prime-llms.txt
- group: commercial
  href: https://artifacts.apis.io/builder-prime/terms/builder-prime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/builder-prime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/builder-prime/privacy/builder-prime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/builder-prime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/builder-prime/eligibility/builder-prime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/builder-prime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/builder-prime/ai-preferences/builder-prime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/builder-prime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/builder-prime/data-license/builder-prime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/builder-prime-data-license.yml
created: '2026-08-08'
description: Builder Prime is an all-in-one CRM and business management platform built for home improvement contractors and remodelers. It combines lead and client management, appointment setting, estimating and price books, proposals and e-signature contracts, project and production scheduling, invoicing and payments, SMS and email communication, marketing automation, and sales reporting in a single multi-tenant web and mobile application. Each customer works from its own subdomain, and Builder Prime exposes a REST "Open API" plus webhooks and a Zapier app so contractors can push leads and pull client, employee, project and appointment data between Builder Prime and lead aggregators, call centers, financing partners, measurement tools and accounting systems.
image: https://cdn.prod.website-files.com/66dacc76fb28939d860bf57c/671740708dbd70842afe1db7_builder-prime-logo.webp
layout: provider
modified: '2026-08-08'
name: Builder Prime
nav: Providers
network: true
overview: 'Builder Prime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Home Improvement, Construction, and Contractors.


  The Builder Prime catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Builder Prime''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 20 more developer resources.'
random_paper: 9
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 36.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.81
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 36.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/builder-prime/builder-prime-2026-09-02T144954.png
security:
- kind: authentication
  name: Builder Prime Authentication
  slug: builder-prime-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Builder Prime Domain Security
  slug: builder-prime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: builder-prime
tags:
- Company
- CRM
- Home Improvement
- Construction
- Contractors
- Remodeling
- Sales
- Estimating
- Project Management
- Lead Management
- Field Service Management
- Software-as-a-Service
website: https://www.builderprime.com/
---
