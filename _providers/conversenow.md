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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/conversenow/security/conversenow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conversenow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conversenow/security/conversenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conversenow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conversenow.ai/
- group: company
  title: ''
  type: Blog
  url: https://conversenow.ai/insights.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conversenow
- group: start
  title: ''
  type: SignUp
  url: https://conversenow.ai/book-demo.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conversenow.ai/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conversenow.ai/privacy-policy.html
- group: auth
  title: ''
  type: Security
  url: https://conversenow.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/conversenow/well-known/conversenow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conversenow-security.txt
- group: agent
  href: https://artifacts.apis.io/conversenow/well-known/conversenow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conversenow-well-known.yml
- group: design
  href: https://artifacts.apis.io/conversenow/lifecycle/conversenow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conversenow-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conversenow.ai/
- group: operate
  href: https://artifacts.apis.io/conversenow/changelog/conversenow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conversenow-changelog.yml
- group: agent
  href: https://artifacts.apis.io/conversenow/llms/conversenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversenow-llms.txt
- group: commercial
  href: https://artifacts.apis.io/conversenow/terms/conversenow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conversenow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conversenow/privacy/conversenow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conversenow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conversenow/eligibility/conversenow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conversenow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conversenow/ai-preferences/conversenow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conversenow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conversenow/data-license/conversenow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conversenow-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: ConverseNow markets an "Order Injection API" as a product on its products page and its own status page monitors a component literally named "API Server", but the only route to it is the "Book a Consultation" form — there is no developer portal, no API reference, and the docs.conversenow.ai and app.conversenow.ai hostnames are dangling DNS records with no listener on port 80 or 443.
  evidence:
  - status: 200
    url: https://conversenow.ai/products.html
  - status: 200
    url: https://conversenow.ai/book-demo.html
  - status: 0
    url: https://docs.conversenow.ai/
  - status: 0
    url: https://developer.conversenow.ai/
  - status: 404
    url: https://conversenow.ai/openapi.json
  - status: 200
    url: https://status.conversenow.ai/
  reason: sales-gate
  state: gated
created: '2026-08-09'
description: ConverseNow is an Austin, Texas voice AI company, founded in 2018, that builds conversational AI virtual assistants which automate restaurant order taking across high-volume voice channels — inbound phone, drive-thru, SMS, and kiosk. The platform uses large language models to understand natural-language orders, suggest upsells, and confirm items in real time, and it markets an "Order Injection API" that pushes completed orders into restaurant point-of-sale and order-management systems. ConverseNow lists integrations with Brink POS, Fiserv, Focus, ItsaCheckmate, NCR Aloha, Olo, PAR, Qu, Xpient, Adora POS, and Deliverect, and reports processing more than two million conversations per month across national QSR brands. It publishes no public developer portal, API reference, or machine-readable specification; API access is reached through a sales consultation.
image: https://storage.googleapis.com/conversenow/static/website/conversenow-logo.svg
layout: provider
modified: '2026-08-09'
name: ConverseNow
nav: Providers
network: true
overview: 'ConverseNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Conversational AI, Restaurant, and Point-of-Sale.


  ConverseNow''s developer surface includes engineering blog, signup flow, changelog, and 17 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 15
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
    operational_transparency: 35.7
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conversenow/conversenow-2026-09-02T145134.png
security:
- kind: domain-security
  name: ConverseNow Domain Security
  slug: conversenow-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ConverseNow Vulnerability Disclosure
  slug: conversenow-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: conversenow
tags:
- Company
- Voice AI
- Conversational AI
- Restaurant
- Point-of-Sale
- Ordering
- Drive-Thru
- Speech Recognition
- Artificial Intelligence
- Food Service
website: https://conversenow.ai/
---
