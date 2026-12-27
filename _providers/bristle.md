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
- group: company
  title: ''
  type: Website
  url: https://bristlehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bristlehealth.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.bristlehealth.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bristlehealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bristlehealth.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.bristlehealth.com/account
- group: agent
  href: https://artifacts.apis.io/bristle/well-known/bristle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bristle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bristle/security/bristle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bristle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bristle/terms/bristle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bristle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bristle/privacy/bristle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bristle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bristle/eligibility/bristle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bristle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bristle/ai-preferences/bristle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bristle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bristle/data-license/bristle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bristle-data-license.yml
created: '2026-07-17'
description: Bristle (Bristle Health) is a consumer health company that makes the world's first at-home oral microbiome saliva test, helping people measure, understand, and improve their oral health. Customers order a mail-in saliva collection kit, and Bristle sequences the oral microbiome to report on bacteria associated with cavities, gum disease, and bad breath, then pairs the results with guidance and a line of targeted oral-care products including probiotics. Bristle also works with dental professionals who offer microbiome testing to their patients. The company sells direct to consumers through a Shopify-hosted storefront at bristlehealth.com and is backed by Initialized Capital. There is no first-party public developer API; this profile captures Bristle's public web, commercial, and security surface for the API Evangelist network.
image: https://www.bristlehealth.com/cdn/shop/files/Group_279493_78d9fe44-a5e3-415a-a7c0-9c25726cfa89.jpg?v=1682616280
layout: provider
modified: '2026-07-18'
name: Bristle
nav: Providers
network: true
overview: 'Bristle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oral Health, Microbiome, and Diagnostics.


  Bristle''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bristle/bristle-2026-08-07T162825.png
security:
- kind: domain-security
  name: Bristle Domain Security
  slug: bristle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bristle
tags:
- Company
- Healthcare
- Oral Health
- Microbiome
- Diagnostics
- At-Home Testing
- Dental
- Wellness
website: https://bristlehealth.com/
---
