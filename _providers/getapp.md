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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.getapp.com/press/
- group: auth
  href: https://artifacts.apis.io/getapp/security/getapp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getapp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getapp/security/getapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getapp.com/category-leaders-methodology/
- group: start
  title: ''
  type: Portal
  url: https://www.gartner.com/en/digital-markets/profiles
- group: company
  title: ''
  type: About
  url: https://www.gartner.com/en/digital-markets/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getapp.com/terms_of_use/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getapp.com/vendor_terms_of_use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getapp.com/privacy_policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getapp.com/data_protection_agreement/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getapp.com/community_guidelines/
- group: docs
  title: ''
  type: Guide
  url: https://www.gartner.com/en/digital-markets/insights/how-to-build-your-brand-with-capterra-getapp-and-software-advice
- group: other
  title: ''
  type: X
  url: https://twitter.com/GetApp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getapp-com-a-gartner-company
created: '2026-03-24'
description: GetApp is a free online resource that helps small businesses find, compare, and choose the best business software for their needs across hundreds of categories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getapp.png
layout: provider
modified: '2026-10-06'
name: GetApp
nav: Providers
network: true
overview: 'GetApp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Business Software, and Software Discovery.


  GetApp''s developer surface includes engineering blog, documentation, developer portal, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 4
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 25.0
    operational_transparency: 9.5
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getapp/getapp-2026-07-25T215714.png
security:
- kind: domain-security
  name: GetApp Domain Security
  slug: getapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GetApp Vulnerability Disclosure
  slug: getapp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getapp
tags:
- B2B
- Business Software
- Software Discovery
website: https://www.getapp.com/
---
