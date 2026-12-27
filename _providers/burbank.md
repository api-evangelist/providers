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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.burbankdev.co.uk/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.burbankdev.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.burbankdev.co.uk/about
- group: company
  title: ''
  type: Blog
  url: https://www.burbankdev.co.uk/blog
- group: operate
  title: ''
  type: Support
  url: https://www.burbankdev.co.uk/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.burbankdev.co.uk/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.burbankdev.co.uk/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/burbank-dev
- group: auth
  href: https://artifacts.apis.io/burbank/security/burbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burbank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/burbank/llms/burbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/burbank-llms.txt
- group: commercial
  href: https://artifacts.apis.io/burbank/terms/burbank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/burbank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/burbank/privacy/burbank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/burbank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/burbank/eligibility/burbank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/burbank-eligibility.yml
created: '2026-07-17'
description: Burbank is a Cardiff and London based payments technology company that builds card-present authentication for online and remote payments. Its flagship Card Present Over Internet (CPoI) technology lets consumers authenticate anywhere using the globally familiar "tap and PIN" gesture, alongside a SoftPOS product and an Issuer Toolkit for identity verification. Burbank ships a white-label SDK (mobile library plus containerized backend services) to issuers, acquirers, and payment service providers to reduce online fraud and improve conversion. Backed by Anthemis, Mouro Capital, and Portfolio Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/burbank.png
layout: provider
modified: '2026-10-06'
name: Burbank
nav: Providers
network: true
overview: 'Burbank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Authentication, Fintech, and Card Present.


  Burbank''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/burbank/burbank-2026-07-25T204111.png
security:
- kind: domain-security
  name: Burbank Domain Security
  slug: burbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: burbank
tags:
- Company
- Payments
- Authentication
- Fintech
- Card Present
- SoftPOS
- Fraud Prevention
- Identity Verification
website: https://www.burbankdev.co.uk/
---
