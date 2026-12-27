---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- group: company
  title: ''
  type: Website
  url: https://viewabo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.viewabo.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.viewabo.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.viewabo.com/users/login
- group: operate
  title: ''
  type: Support
  url: https://support.viewabo.com
- group: company
  title: ''
  type: Blog
  url: https://blog.viewabo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viewabo.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viewabo.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.viewabo.com/legal/security
- group: auth
  href: https://artifacts.apis.io/viewabo/security/viewabo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/viewabo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/viewabo/security/viewabo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viewabo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/viewabo/llms/viewabo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viewabo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/viewabo/terms/viewabo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viewabo-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/viewabo/ai-preferences/viewabo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viewabo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/viewabo/data-license/viewabo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viewabo-data-license.yml
created: '2026-07-17'
description: Viewabo is an interactive visual product-support platform for modern customer experience, product, and field-service teams. A support agent sends a browser link to anyone on-site; the customer taps it and shares their smartphone camera in real time — with no app download and no account required — so the team can see the problem live through the customer's camera, guide a remote fix, and confirm whether an on-site dispatch is actually needed. Hardware makers, equipment manufacturers, and medical/industrial product teams use it to cut truck rolls, resolve tickets faster, and triage before dispatch. Pricing is usage-based per video session with unlimited seats.
image: https://www.viewabo.com/images/logo-reverse-c4a697b7.png
layout: provider
modified: '2026-07-21'
name: Viewabo
nav: Providers
network: true
overview: 'Viewabo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual Support, Customer Service, Field Service Management, and Remote Assistance.


  Viewabo''s developer surface includes pricing, signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 17.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viewabo/viewabo-2026-09-02T165959.png
security:
- kind: domain-security
  name: Viewabo Domain Security
  slug: viewabo-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Viewabo Vulnerability Disclosure
  slug: viewabo-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: viewabo
tags:
- Company
- Visual Support
- Customer Service
- Field Service Management
- Remote Assistance
- Video Support
- Customer Experience
website: https://viewabo.com
---
