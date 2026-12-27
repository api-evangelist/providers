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
  type: Website
  url: https://www.claimsorted.com
- group: operate
  title: ''
  type: Support
  url: mailto:info@claimsorted.com
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/claimsorted
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.claimsorted.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.claimsorted.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/claimsorted/security/claimsorted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claimsorted-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/claimsorted/terms/claimsorted-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/claimsorted-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/claimsorted/privacy/claimsorted-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claimsorted-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claimsorted/eligibility/claimsorted-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/claimsorted-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/claimsorted/data-license/claimsorted-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/claimsorted-data-license.yml
created: '2026-07-17'
description: ClaimSorted is a tech-enabled third-party administrator (TPA) for insurance claims, combining human claims-handling expertise with proprietary technology to process claims faster while lowering operating costs and fraud leakage for MGAs and insurance carriers. It offers a white-label electronic Notice of Loss (eNOL) intake system, a policyholder Claims Portal for status tracking and document upload, automated assessment workflows, and fraud-detection algorithms, with reporting delivered daily, weekly, or monthly and as live data feeds over SFTP/API. ClaimSorted supports commercial and personal property, auto, small commercial, general liability, accident & health, travel, and warranty lines of business, serving 30+ clients including Axis and Lloyd's.
image: https://cdn.prod.website-files.com/666725ccaf80f4386110272b/66896f0256399456a216cac3_open_img.png
layout: provider
modified: '2026-07-18'
name: ClaimSorted
nav: Providers
network: true
overview: 'ClaimSorted is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Claims, and Claims Management.


  ClaimSorted''s developer surface includes support and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/claimsorted/claimsorted-2026-07-25T205452.png
security:
- kind: domain-security
  name: ClaimSorted Domain Security
  slug: claimsorted-domain-security
  summary_line: TLSv1.3 · DMARC
slug: claimsorted
tags:
- Company
- Insurtech
- Insurance
- Claims
- Claims Management
- Third-Party Administrator
- Fraud Prevention
website: https://www.claimsorted.com
---
