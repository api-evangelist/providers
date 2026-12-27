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
  href: https://artifacts.apis.io/elyra/security/elyra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elyra-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.elyrasystems.com/
- group: company
  title: ''
  type: About
  url: https://www.elyrasystems.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.elyrasystems.com/resources/help
- group: company
  title: ''
  type: Blog
  url: https://www.elyrasystems.com/blog
- group: operate
  title: Product Updates
  type: ChangeLog
  url: https://www.elyrasystems.com/resources/updates
- group: start
  title: Login
  type: SignUp
  url: https://app.elyrasystems.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elyrasystems.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elyrasystems.com/privacy
- group: auth
  title: GDPR compliant, SOC 2 in progress
  type: Compliance
  url: https://trust.elyrasystems.com/
- group: auth
  title: Vulnerability reporting via Trust Center
  type: Security
  url: https://trust.elyrasystems.com/
- group: auth
  href: https://artifacts.apis.io/elyra/security/elyra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elyra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/elyra/terms/elyra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elyra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elyra/privacy/elyra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elyra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elyra/compliance/elyra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elyra-compliance.yml
- group: other
  href: https://artifacts.apis.io/elyra/eligibility/elyra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elyra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elyra/ai-preferences/elyra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elyra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elyra/data-license/elyra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elyra-data-license.yml
created: '2026-07-17'
description: Elyra is an AI-powered restaurant operations and reservation platform, backed by Y Combinator (Spring 2026 batch) and founded in Stockholm by Felix Odeberg Glasenapp and Alan Mando. The product combines an AI voice agent that answers reservation phone calls, an email concierge that handles confirmations and follow-ups, guest intelligence that builds diner profiles from preferences and booking history, smart table-allocation and walk-in optimization, plus analytics and campaign outreach tooling. It serves restaurant groups primarily across Scandinavia, addressing the roughly 40% of incoming calls restaurants miss and the booking delays that follow. Elyra operates as a business-facing SaaS application at app.elyrasystems.com and does not currently publish a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elyra.png
layout: provider
modified: '2026-07-19'
name: Elyra
nav: Providers
network: true
overview: 'Elyra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant Technology, Reservations, Artificial Intelligence, and Hospitality.


  Elyra''s developer surface includes support, engineering blog, changelog, signup flow, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elyra/elyra-2026-07-25T213212.png
security:
- kind: domain-security
  name: Elyra Domain Security
  slug: elyra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Elyra Trust Center
  slug: elyra-trust-center
  summary_line: GDPR, SOC 2
slug: elyra
tags:
- Company
- Restaurant Technology
- Reservations
- Artificial Intelligence
- Hospitality
- Voice Agents
- Software-as-a-Service
website: https://www.elyrasystems.com/
---
