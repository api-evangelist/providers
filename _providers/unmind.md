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
- group: company
  title: ''
  type: Website
  url: https://unmind.com/
- group: company
  title: ''
  type: Blog
  url: https://unmind.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.unmind.com/en
- group: start
  title: ''
  type: Login
  url: https://search.unmind.com/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unmind.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unmind.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unmind
- group: auth
  href: https://artifacts.apis.io/unmind/security/unmind-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unmind-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.unmind.com/
- group: auth
  href: https://artifacts.apis.io/unmind/security/unmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unmind-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/unmind/llms/unmind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unmind-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unmind/terms/unmind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unmind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unmind/privacy/unmind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unmind-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/unmind/ai-preferences/unmind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unmind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unmind/data-license/unmind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unmind-data-license.yml
created: '2026-07-17'
description: Unmind is a workplace mental health platform that supports employees, develops leaders, and strengthens organisational performance through therapy, coaching, manager training, crisis care, an Employee Assistance Programme (EAP), wellbeing content, insights and assessments, and Nova, an AI wellbeing coach. Customers include Uber, MLB, Samsung, British Airways, Diageo, and the NHS. Unmind publishes no public developer API; api.unmind.com is a private Apollo GraphQL backend serving its own apps.
image: https://images.prismic.io/unmind/aTGfB3NYClf9n1CM_unmind.png?auto=format,compress
layout: provider
modified: '2026-07-21'
name: Unmind
nav: Providers
network: true
overview: 'Unmind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Mental Health, Employee Wellbeing, and EAP.


  Unmind''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unmind/unmind-2026-09-02T164955.png
security:
- kind: domain-security
  name: Unmind Domain Security
  slug: unmind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Unmind Trust Center
  slug: unmind-trust-center
  summary_line: ISO 27001, Cyber Essentials, GDPR
slug: unmind
tags:
- Company
- Health Tech
- Mental Health
- Employee Wellbeing
- EAP
- Coaching
- Human Resources
website: https://unmind.com/
---
