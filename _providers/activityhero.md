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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ActivityHero's provider integration surface — outbound, HMAC-SHA256-signed JSON webhooks that sync registrations and activity schedules between ActivityHero and a provider's own systems (configured un
  name: ActivityHero Registration & Schedule Webhooks
  slug: activityhero-registration-schedule-webhooks
artifact_total: 4
asyncapis:
- description: ''
  name: Activityhero Webhooks
  slug: activityhero-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.activityhero.com/blog/feed/
- group: design
  href: https://artifacts.apis.io/activityhero/asyncapi/activityhero-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/activityhero-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/activityhero/authentication/activityhero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/activityhero-authentication.yml
- group: design
  href: https://artifacts.apis.io/activityhero/conventions/activityhero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/activityhero-conventions.yml
- group: agent
  href: https://artifacts.apis.io/activityhero/well-known/activityhero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/activityhero-well-known.yml
- group: agent
  href: https://artifacts.apis.io/activityhero/llms/activityhero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/activityhero-llms.txt
- group: auth
  href: https://artifacts.apis.io/activityhero/security/activityhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/activityhero-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.activityhero.com/api
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.activityhero.com
- group: company
  title: ''
  type: Blog
  url: https://www.activityhero.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://business.activityhero.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://activityhero.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://activityhero.com/pages/privacy
- group: company
  title: ''
  type: Website
  url: https://activityhero.com
- group: commercial
  href: https://artifacts.apis.io/activityhero/terms/activityhero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/activityhero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/activityhero/privacy/activityhero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/activityhero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/activityhero/eligibility/activityhero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/activityhero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/activityhero/ai-preferences/activityhero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/activityhero-ai-preferences.yml
created: '2026-07-17'
description: ActivityHero is an online marketplace connecting families with kids' camps, classes, and enrichment activities — a one-stop shop to find top-rated summer camps, holiday camps, and after-school classes near you across categories like art, science, sports, dance, and online programs. For activity providers it offers marketing and registration software (MarketingHero and custom registration software) plus programs for school districts. ActivityHero's developer surface is a provider integration built on outbound, HMAC-SHA256 signed JSON webhooks (a Registration API and a Schedule API) rather than a public REST API; it was surfaced as a portfolio company of 500 Global and enriched into the API Evangelist network from its published help-center docs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/activityhero.png
layout: provider
modified: '2026-10-06'
name: ActivityHero
nav: Providers
network: true
overview: 'ActivityHero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Kids Activities, Camps, Classes, and Marketplace.


  The ActivityHero catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ActivityHero''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 30.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 30.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/activityhero/activityhero-2026-07-25T181531.png
security:
- kind: authentication
  name: ActivityHero Authentication
  slug: activityhero-authentication
  summary_line: signature · 1 scheme
- kind: domain-security
  name: ActivityHero Domain Security
  slug: activityhero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: activityhero
tags:
- Company
- Kids Activities
- Camps
- Classes
- Marketplace
- Registration
- Webhook
- Education
website: https://activityhero.com
---
