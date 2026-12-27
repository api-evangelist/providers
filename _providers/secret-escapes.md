---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.secretescapes.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.secretescapes.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.secretescapes.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.secretescapes.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.secretescapes.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/secret-escapes/well-known/secret-escapes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secret-escapes-security.txt
- group: agent
  href: https://artifacts.apis.io/secret-escapes/well-known/secret-escapes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secret-escapes-well-known.yml
- group: auth
  href: https://artifacts.apis.io/secret-escapes/security/secret-escapes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secret-escapes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secret-escapes/security/secret-escapes-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/secret-escapes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secret-escapes/security/secret-escapes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secret-escapes-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/secret-escapes/terms/secret-escapes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secret-escapes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secret-escapes/privacy/secret-escapes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secret-escapes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/secret-escapes/eligibility/secret-escapes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secret-escapes-eligibility.yml
created: '2026-07-17'
description: Secret Escapes is a members-only luxury travel and holiday flash-sales platform that negotiates exclusive, time-limited discounts on hand-picked hotels, city breaks, and package holidays for its members, surfacing over 200 curated sales each week across the UK and international markets. Founded in London and backed by GV and Index Ventures, it operates on an invitation/membership model rather than a public developer platform; no public API surface is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/secret-escapes.png
layout: provider
modified: '2026-07-21'
name: Secret Escapes
nav: Providers
network: true
overview: 'Secret Escapes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Hospitality, and E-Commerce.


  Secret Escapes'' developer surface includes support and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secret-escapes/secret-escapes-2026-09-02T154712.png
security:
- kind: domain-security
  name: Secret Escapes Domain Security
  slug: secret-escapes-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Secret Escapes Vulnerability Disclosure
  slug: secret-escapes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: secret-escapes
tags:
- Company
- Consumer
- Travel
- Hospitality
- E-Commerce
- Membership
- Flash Sales
website: https://www.secretescapes.com
---
