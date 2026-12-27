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
  href: https://artifacts.apis.io/ash-wellness/hosts/ash-wellness-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ash-wellness-hosts.yml
- group: other
  href: https://artifacts.apis.io/ash-wellness/vendors/ash-wellness-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ash-wellness-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.poweredbyash.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.poweredbyash.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ashwellness.io/password
- group: auth
  href: https://artifacts.apis.io/ash-wellness/security/ash-wellness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ash-wellness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.poweredbyash.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.poweredbyash.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.poweredbyash.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poweredbyash.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poweredbyash.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.poweredbyash.com/hc/en-us/requests/new?ticket_form_id=53262861689876
- group: commercial
  href: https://artifacts.apis.io/ash-wellness/terms/ash-wellness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ash-wellness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ash-wellness/privacy/ash-wellness-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ash-wellness-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ash-wellness/compliance/ash-wellness-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ash-wellness-compliance.yml
- group: other
  href: https://artifacts.apis.io/ash-wellness/eligibility/ash-wellness-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ash-wellness-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ash-wellness/ai-preferences/ash-wellness-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ash-wellness-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ash-wellness/data-license/ash-wellness-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ash-wellness-data-license.yml
coverage:
  checked: 2026-09-26
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.poweredbyash.com/about-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Ash Wellness provides at‑home health testing solutions for organizations, enabling health plans and public health entities to close care gaps with convenient, accurate diagnostics. Their platform offers a range of testing kits for infectious disease, cancer screening, chronic conditions, hormonal health, and environmental health, supported by a digital health integration and robust data reporting.
image: https://cdn.prod.website-files.com/679ae4c97905c168c32b0d7d/67c231073af05b85b53a6f79_Ash_og_image.avif
layout: provider
modified: '2026-09-26'
name: Ash Wellness
nav: Providers
network: true
overview: 'Ash Wellness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Tech, Diagnostics, At-Home Testing, Healthcare, and B2B.


  Ash Wellness'' developer surface includes documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 20.9
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ash-wellness/ash-wellness-2026-10-11T100536.png
security:
- kind: domain-security
  name: Ash Wellness Domain Security
  slug: ash-wellness-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ash-wellness
tags:
- Health Tech
- Diagnostics
- At-Home Testing
- Healthcare
- B2B
website: https://www.poweredbyash.com/
---
