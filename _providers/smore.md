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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/smore/security/smore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smore.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smore.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://secure.smore.com/signup
- group: start
  title: ''
  type: Login
  url: https://secure.smore.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smore.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smore.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.smore.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.smore.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.schoolstatus.com/schoolstatus-help-center
- group: commercial
  href: https://artifacts.apis.io/smore/terms/smore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smore/privacy/smore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smore/eligibility/smore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smore-eligibility.yml
created: '2026-07-17'
description: Smore is a newsletter and flyer builder purpose-built for educators, schools, and districts, letting teachers and administrators create accessible, mobile-friendly digital newsletters from customizable templates to keep families and staff informed. The product emphasizes WCAG AA accessibility, translation for multilingual families, and engagement analytics on opens and clicks. Smore is now part of SchoolStatus, the family-engagement platform. It was surfaced as a Techstars portfolio company and added to the API Evangelist network. As of this enrichment pass Smore publishes no public developer program, API, developer portal, or OpenAPI surface — this profile captures its identity, public web properties, and probed domain security posture only.
image: https://www.smore.com/wp-content/uploads/Meta-image_Home-Page.png
layout: provider
modified: '2026-07-21'
name: Smore
nav: Providers
network: true
overview: 'Smore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Newsletters, and Communications.


  Smore''s developer surface includes pricing, signup flow, engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smore/smore-2026-09-02T155951.png
security:
- kind: domain-security
  name: Smore Domain Security
  slug: smore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smore
tags:
- Company
- Education
- EdTech
- Newsletters
- Communications
- Family Engagement
- Schools
- Content Creation
website: https://www.smore.com/
---
