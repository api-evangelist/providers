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
  href: https://artifacts.apis.io/bindery/security/bindery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bindery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.binderybooks.com/
- group: operate
  title: ''
  type: Support
  url: https://binderybooks.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://binderybooks.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://binderybooks.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://forms.gle/i8eD5154XSP6a1yC9
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bindery-books/
- group: commercial
  href: https://artifacts.apis.io/bindery/terms/bindery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bindery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bindery/privacy/bindery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bindery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bindery/eligibility/bindery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bindery-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bindery/ai-preferences/bindery-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bindery-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bindery/data-license/bindery-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bindery-data-license.yml
created: '2026-07-17'
description: Bindery (Bindery Books) is a community-driven, influencer-led book publishing platform and marketplace founded by Matt Kaye and Meg Harvey. It pairs established book "tastemakers" — social-media book reviewers and BookTok / Bookstagram creators — with emerging authors, letting each tastemaker run their own micro-imprint (Ezeekat Press, Boundless Press, Skies Press, and others), acquire titles, weigh in on creative decisions, and promote them to their communities in exchange for a share of net earnings. Often described as "Patreon meets publishing," Bindery combines traditional trade distribution and marketing with paid membership communities, a bookshop, exclusive reviews and author interviews, and iOS and Android apps. The company is backed by Bloomberg Beta.
image: https://www.binderybooks.com/images/brochure/logo-animated-bw.gif
layout: provider
modified: '2026-07-18'
name: Bindery
nav: Providers
network: true
overview: 'Bindery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Publishing, Books, Community, and Book Clubs.


  Bindery''s developer surface includes support, signup flow, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bindery/bindery-2026-07-25T203016.png
security:
- kind: domain-security
  name: Bindery Domain Security
  slug: bindery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bindery
tags:
- Company
- Publishing
- Books
- Community
- Book Clubs
- Media
- Membership
- Consumer
- Marketplace
website: https://www.binderybooks.com/
---
