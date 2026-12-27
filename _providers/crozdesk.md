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
  href: https://artifacts.apis.io/crozdesk/security/crozdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crozdesk-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crozdesk
- group: company
  title: Crozdesk Website
  type: Website
  url: https://crozdesk.com/
- group: company
  title: About Us
  type: About
  url: https://crozdesk.com/about-us
- group: other
  title: Software Categories
  type: Categories
  url: https://crozdesk.com/browse
- group: start
  title: Vendor Portal (SoftwareSelect)
  type: Portal
  url: https://vendor.crozdesk.com/
- group: start
  title: Login
  type: Login
  url: https://crozdesk.com/community/users/sign_in
- group: operate
  title: Contact Us
  type: Contact
  url: https://crozdesk.com/contact-us
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://crozdesk.com/privacy-policy
- group: commercial
  title: Vendor Policy
  type: TermsOfService
  url: https://vendor.crozdesk.com/vendor-policy
- group: company
  title: Crozdesk Blog
  type: Blog
  url: https://blog.crozdesk.com/
- group: other
  title: Crozdesk on X
  type: X
  url: https://x.com/crozdesk
- group: company
  title: Crozdesk on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/crozdesk
- group: company
  title: Crozdesk on Facebook
  type: Facebook
  url: https://www.facebook.com/crozdesk/
- group: commercial
  href: https://artifacts.apis.io/crozdesk/terms/crozdesk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crozdesk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crozdesk/privacy/crozdesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crozdesk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crozdesk/eligibility/crozdesk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crozdesk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crozdesk/data-license/crozdesk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crozdesk-data-license.yml
created: '2026-03-24'
description: Crozdesk helps businesses find and compare software across all major software categories. The platform indexes 43,000+ products across 377+ categories with expert reviews, user ratings, and AI-powered recommendations to guide software purchasing decisions. Vendors can list and advertise their products through the SoftwareSelect vendor portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crozdesk.png
layout: provider
modified: '2026-04-28'
name: Crozdesk
nav: Providers
network: true
overview: 'Crozdesk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Software-as-a-Service, Software Discovery, Reviews, and Vendor Marketplace.


  Crozdesk''s developer surface includes developer portal, engineering blog, and 16 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/crozdesk/crozdesk-2026-06-20T175257.png
security:
- kind: domain-security
  name: Crozdesk Domain Security
  slug: crozdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crozdesk
tags:
- B2B
- Software-as-a-Service
- Software Discovery
- Reviews
- Vendor Marketplace
website: https://crozdesk.com/
---
