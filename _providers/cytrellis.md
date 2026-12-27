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
  href: https://artifacts.apis.io/cytrellis/hosts/cytrellis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cytrellis-hosts.yml
- group: other
  href: https://artifacts.apis.io/cytrellis/vendors/cytrellis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cytrellis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cytrellis/security/cytrellis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cytrellis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cytrellis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cytrellis.com/technology/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cytrellis.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cytrellis.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.cytrellis.com/about-us/our-vision/
- group: other
  title: ''
  type: Team
  url: https://www.cytrellis.com/about-us/our-team/
- group: operate
  title: ''
  type: Contact
  url: https://www.cytrellis.com/contact-us/
- group: company
  title: ''
  type: News
  url: https://www.cytrellis.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.cytrellis.com/home/join-our-team/
- group: commercial
  href: https://artifacts.apis.io/cytrellis/terms/cytrellis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cytrellis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cytrellis/privacy/cytrellis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cytrellis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cytrellis/eligibility/cytrellis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cytrellis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cytrellis/ai-preferences/cytrellis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cytrellis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cytrellis/data-license/cytrellis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cytrellis-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Cytrellis website provides no developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://www.cytrellis.com
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Cytrellis, Inc. is a medical technology company focused on aesthetic devices, developing and commercializing first‑in‑class micro‑coring technology. Their flagship product, ellacor®, offers FDA‑cleared skin‑removal treatment, aiming to improve age‑related skin changes and restore youthful appearance.
layout: provider
modified: '2026-10-21'
name: Cytrellis
nav: Providers
network: true
overview: 'Cytrellis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aesthetic Devices, Medical Technology, FDA Cleared, Skin Treatment, and Micro-Coring.


  Cytrellis'' developer surface includes documentation, product news, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cytrellis/cytrellis-2026-11-03T130002.png
security:
- kind: domain-security
  name: Cytrellis Domain Security
  slug: cytrellis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cytrellis
tags:
- Aesthetic Devices
- Medical Technology
- FDA Cleared
- Skin Treatment
- Micro-Coring
website: https://www.cytrellis.com/
---
