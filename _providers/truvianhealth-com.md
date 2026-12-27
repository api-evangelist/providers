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
- group: other
  href: https://artifacts.apis.io/truvianhealth-com/hosts/truvianhealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truvianhealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/truvianhealth-com/vendors/truvianhealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truvianhealth-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/truvianhealth-com/security/truvianhealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truvianhealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truvianhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.truvianhealth.com/evidence
- group: start
  title: ''
  type: GettingStarted
  url: https://www.truvianhealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.truvianhealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truvianhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truvianhealth.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/truvianhealth-com/terms/truvianhealth-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truvianhealth-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truvianhealth-com/privacy/truvianhealth-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truvianhealth-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truvianhealth-com/eligibility/truvianhealth-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truvianhealth-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/truvianhealth-com/data-license/truvianhealth-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/truvianhealth-com-data-license.yml
created: '2026-10-24'
description: Truvian Health provides a benchtop blood testing platform called TruVerus™ that delivers comprehensive clinical chemistry, immunoassay, and hematology results within minutes at the point of care. The FDA-cleared system integrates multiple assay technologies into a single automated workflow, enabling healthcare providers to obtain rapid, accurate lab results during patient encounters, improving decision‑making and reducing turnaround time. Truvian aims to transform laboratory testing by offering a compact, fully automated solution that simplifies operations and expands access to essential diagnostics.
image: https://cdn.prod.website-files.com/6a615dd7a4f887f0d40f0815/6a653e7787226e24626f1d53_85f57ecf614c5f92b364d825e8f81c88_Truvian_OG_1200x630.avif
layout: provider
modified: '2026-10-24'
name: Truvian
nav: Providers
network: true
overview: 'Truvian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Diagnostics, Point of Care, and FDA Cleared.


  Truvian''s developer surface includes documentation, getting-started guide, support, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.39
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truvianhealth-com/truvianhealth-com-2026-11-03T145125.png
security:
- kind: domain-security
  name: Truvian Domain Security
  slug: truvianhealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truvianhealth-com
tags:
- Company
- Health Tech
- Diagnostics
- Point of Care
- FDA Cleared
website: https://www.truvianhealth.com/
---
