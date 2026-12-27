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
  band: agent-aware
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
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/magic/security/magic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmagic.com
- group: company
  title: ''
  type: Blog
  url: https://getmagic.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://getmagic.com/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmagic.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmagic.com/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://workspace.getmagic.com
- group: commercial
  href: https://artifacts.apis.io/magic/terms/magic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/magic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/magic/privacy/magic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/magic/eligibility/magic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/magic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/magic/data-license/magic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/magic-data-license.yml
created: '2026-07-17'
description: Magic, Inc. is a Y Combinator-backed virtual assistant company that matches busy professionals, executives, and entrepreneurs with dedicated, vetted human assistants rather than AI bots. Through its Magic Match screening (assistants drawn from the top 0.5% of applicants), Magic 24/7 backup coverage, and ongoing training, the service handles email and inbox management, calendar and scheduling, travel planning, customer support, research, data entry, and other recurring business and personal tasks. Magic is a consumer- and business-facing staffing/concierge service delivered through a web workspace; it does not publish a public developer API, OpenAPI specification, SDKs, or webhook surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magic.png
layout: provider
modified: '2026-07-20'
name: Magic
nav: Providers
network: true
overview: 'Magic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Assistant, Outsourcing, Productivity, and Staffing.


  Magic''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magic/magic-2026-07-25T225842.png
security:
- kind: domain-security
  name: Magic Domain Security
  slug: magic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magic
tags:
- Company
- Virtual Assistant
- Outsourcing
- Productivity
- Staffing
- Concierge
- Business Services
website: https://getmagic.com
---
