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
- group: auth
  href: https://artifacts.apis.io/hi-marley/security/hi-marley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hi-marley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.himarley.com
- group: company
  title: ''
  type: Blog
  url: https://www.himarley.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.himarley.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.himarley.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.himarley.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/hi-marley/terms/hi-marley-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hi-marley-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hi-marley/privacy/hi-marley-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hi-marley-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hi-marley/eligibility/hi-marley-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hi-marley-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hi-marley/data-license/hi-marley-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hi-marley-data-license.yml
created: '2026-07-17'
description: Hi Marley is an intelligent conversational platform built for the property and casualty (P&C) insurance industry, delivering carrier-to-policyholder communication over SMS. The platform connects carriers, policyholders, and service providers through a single messaging fabric to streamline claims — including Conversational FNOL (First Notice of Loss) intake, Total Loss Assist for auto claims, and Workflow Assist for property claims — layered with AI coaching, sentiment analysis, and data insights. Trusted by 130+ carriers, including four of the top ten U.S. insurers across auto, property, and workers compensation lines. Hi Marley is backed by Emergence Capital and True Ventures. No public developer platform, API documentation, or self-service onboarding was found; the product is delivered as a closed SaaS to insurance carriers.
image: https://www.himarley.com/wp-content/uploads/2021/10/FB_2.png
layout: provider
modified: '2026-07-19'
name: Hi Marley
nav: Providers
network: true
overview: 'Hi Marley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance Tech, Insurance, Claims, and Messaging.


  Hi Marley''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hi-marley/hi-marley-2026-07-25T221132.png
security:
- kind: domain-security
  name: Hi Marley Domain Security
  slug: hi-marley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hi-marley
tags:
- Company
- Insurance Tech
- Insurance
- Claims
- Messaging
- SMS
- Conversational AI
- Property and Casualty
- Customer Communication
- FNOL
website: https://www.himarley.com
---
