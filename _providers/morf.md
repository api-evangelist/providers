---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Morf's REST API and webhook surface for building healthcare automation workflows. Webhooks from source applications are ingested at api.morf.healthcare/webhooks/ and processed into events that trigger
  name: Morf API
  slug: morf-api
artifact_total: 9
asyncapis:
- description: ''
  name: Morf Webhooks
  slug: morf-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/morf/plans/morf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/morf-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/morf/security/morf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/morf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/morf/security/morf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morf.health/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.morf.health/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.morf.health/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.morf.health/libraries/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.morf.health/morf_dashboard/overview
- group: other
  title: ''
  type: HowItWorks
  url: https://www.morf.health/how-it-works
- group: build
  title: ''
  type: Integrations
  url: https://www.morf.health/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.morf.health/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.morf.health/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.morf.health/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.morf.health/
- group: operate
  title: ''
  type: Support
  url: https://www.morf.health/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.morf.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.morf.health/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morfhealth
- group: auth
  title: ''
  type: Compliance
  url: https://trust.morf.health/
- group: agent
  href: https://artifacts.apis.io/morf/llms/morf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morf-llms.txt
- group: agent
  href: https://artifacts.apis.io/morf/well-known/morf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morf-well-known.yml
- group: auth
  href: https://artifacts.apis.io/morf/authentication/morf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morf-authentication.yml
- group: auth
  href: https://artifacts.apis.io/morf/scopes/morf-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/morf-scopes.yml
- group: design
  href: https://artifacts.apis.io/morf/conventions/morf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/morf-conventions.yml
- group: design
  href: https://artifacts.apis.io/morf/asyncapi/morf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/morf-webhooks.yml
- group: design
  href: https://artifacts.apis.io/morf/conformance/morf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morf-conformance.yml
- group: design
  href: https://artifacts.apis.io/morf/lifecycle/morf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/morf-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/morf/terms/morf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/morf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/morf/privacy/morf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/morf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/morf/compliance/morf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/morf-compliance.yml
- group: other
  href: https://artifacts.apis.io/morf/eligibility/morf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/morf-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/morf/data-license/morf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/morf-data-license.yml
created: '2026-07-17'
description: Morf is a HIPAA-compliant healthcare automation and integration platform that connects EHRs, CRMs, payment systems, and communication tools so digital health teams can eliminate manual work and put patient outreach on autopilot. Workflows are triggered by inbound webhooks from source applications (Healthie, Elation, Medplum, Feathery, athenahealth, Cerbo, DrChrono, Hint Health, and dozens more), which Morf processes into events that fan out to actions across 30+ connected applications. The platform exposes a REST API at api.morf.healthcare secured with API keys and OAuth 2.0 / OpenID Connect (auth.morf.health), a webhook ingestion surface, an integration/action catalog of 170+ pre-built actions, and Flo AI, a no-code workflow co-pilot.
finops:
- has_sources: true
  method: derived
  name: Morf Finops
  primary_unit: subscription
  service_category: ''
  slug: morf-finops
  template: false
image: https://cdn.sanity.io/images/teurbt0n/production/9e3de2ea4057cbaef5c3b8c011b87232520081e0-1200x630.jpg?w=1200
layout: provider
modified: '2026-07-20'
name: Morf
nav: Providers
network: true
overview: 'Morf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Automation, and Integration.


  The Morf catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Morf''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 25 more developer resources.'
plans:
- name: Morf Plans Pricing
  plan_count: 6
  slug: morf-plans-pricing
- name: Morf Price Estimates
  plan_count: 0
  slug: morf-price-estimates
random_paper: 36
scopes:
- name: Morf Scopes
  scope_count: 6
  slug: morf-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 44.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.25
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 46.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/morf/morf-2026-08-07T184304.png
security:
- kind: authentication
  name: Morf Authentication
  slug: morf-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Morf Domain Security
  slug: morf-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Morf Trust Center
  slug: morf-trust-center
  summary_line: SOC 2, HIPAA
slug: morf
tags:
- Company
- Healthcare
- Health IT
- Automation
- Integration
- iPaaS
- Webhook
- Electronic Health Records
- Patient Communication
- HIPAA
- Workflows
- Digital Health
website: https://morf.health/
---
