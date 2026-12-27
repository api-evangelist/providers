---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.salesape.ai/articles
- group: company
  title: ''
  type: Website
  url: https://www.salesape.ai
- group: start
  title: ''
  type: Login
  url: https://app.salesape.ai/login
- group: operate
  title: ''
  type: Support
  url: https://hub.salesape.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesape.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesape.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesape.ai/privacy-policy
- group: design
  href: https://artifacts.apis.io/salesape/lifecycle/salesape-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesape-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/salesape/security/salesape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesape-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/salesape/terms/salesape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salesape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salesape/privacy/salesape-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesape-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salesape/eligibility/salesape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salesape-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/salesape/ai-preferences/salesape-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/salesape-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/salesape/data-license/salesape-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salesape-data-license.yml
created: '2026-07-17'
description: 'SalesAPE.ai (operated by AI AGENT GROUP LTD, a UK-registered company) builds AI sales assistants that automatically engage and qualify inbound leads across email, SMS, web chat, and WhatsApp. Its AI agents respond to prospects 24/7, qualify them, and book sales appointments so human teams focus on closing. SalesAPE connects to CRMs and automation tools including HubSpot, Salesforce, Zoho, and Zapier (100+ integrations), logging and summarizing conversations back into the CRM. It was surfaced as a portfolio company of Northzone and added to the API Evangelist network. As of this enrichment pass SalesAPE publishes no public developer portal, API reference, or OpenAPI; it exposes a customer app, a hosted status page, and standard legal pages. Sector: enterprise; AI.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salesape.png
layout: provider
modified: '2026-10-06'
name: Salesape
nav: Providers
network: true
overview: 'Salesape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, Sales, and Lead Qualification.


  Salesape''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salesape/salesape-2026-09-02T154322.png
security:
- kind: domain-security
  name: Salesape Domain Security
  slug: salesape-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salesape
tags:
- Company
- Enterprise
- Artificial Intelligence
- Sales
- Lead Qualification
- AI Agents
- CRM
- Conversational AI
website: https://www.salesape.ai
---
