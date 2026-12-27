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
- group: company
  title: ''
  type: Website
  url: https://vendorpm.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vendorpm.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://vendorpm.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.vendorpm.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.vendorpm.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://app.vendorpm.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendorpm.com/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendorpm.com/privacy-policy-usa
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.vendorpm.com/
- group: auth
  href: https://artifacts.apis.io/vendorpm/security/vendorpm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendorpm-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vendorpm/terms/vendorpm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vendorpm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vendorpm/privacy/vendorpm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vendorpm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vendorpm/eligibility/vendorpm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vendorpm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vendorpm/ai-preferences/vendorpm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vendorpm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vendorpm/data-license/vendorpm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vendorpm-data-license.yml
created: '2026-07-17'
description: VendorPM is a PropTech procurement and vendor-lifecycle-management platform for the commercial real estate industry, unifying vendor credentialing, compliance screening, eTendering/eBidding, procurement, and contract management under a single login. Its marketplace connects property managers with a network of 50,000+ vendors to fulfill building services and contracts of all sizes, while an AI Procurement CoPilot surfaces recommendations and a Yardi Voyager ERP integration syncs vendor compliance and profile data. VendorPM serves 100+ property management groups and 6,000+ buildings across the US and Canada. This profile was surfaced as a Bessemer Venture Partners portfolio company; VendorPM exposes no public self-serve developer API — its Yardi/ERP integration is provisioned through a Customer Success Manager.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vendorpm.png
layout: provider
modified: '2026-07-21'
name: VendorPM
nav: Providers
network: true
overview: 'VendorPM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, PropTech, Procurement, and Real Estate.


  VendorPM''s developer surface includes pricing, engineering blog, support, signup flow, changelog, and 10 more developer resources.'
random_paper: 35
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
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 10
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
screenshot: https://apis.io/screenshots/vendorpm/vendorpm-2026-09-02T165634.png
security:
- kind: domain-security
  name: VendorPM Domain Security
  slug: vendorpm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vendorpm
tags:
- Company
- Vertical Software
- PropTech
- Procurement
- Real Estate
- Property Management
- Vendor Management
- Contract Management
- Compliance
website: https://vendorpm.com/
---
