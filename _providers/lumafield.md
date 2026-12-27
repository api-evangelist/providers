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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.lumafield.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.lumafield.com
- group: operate
  title: ''
  type: Support
  url: https://support.lumafield.com
- group: company
  title: ''
  type: Blog
  url: https://www.lumafield.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.lumafield.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lumafield.com/platform/voyager-release-notes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumafield.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lumafield.com/legal/servicesagreement
- group: agent
  href: https://artifacts.apis.io/lumafield/llms/lumafield-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumafield-llms.txt
- group: auth
  href: https://artifacts.apis.io/lumafield/security/lumafield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumafield-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lumafield/terms/lumafield-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumafield-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumafield/privacy/lumafield-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumafield-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumafield/eligibility/lumafield-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumafield-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lumafield/data-license/lumafield-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumafield-data-license.yml
created: '2026-07-17'
description: Lumafield is a manufacturing technology company that builds accessible industrial X-ray computed tomography (CT) scanning hardware and AI-powered cloud analysis software. Its Neptune and Triton scanners pair with the Voyager cloud platform so engineers and manufacturers can inspect the inside of parts non-destructively, measure dimensions and GD&T against CAD, detect porosity, cracks, inclusions and wall-thickness defects, and automate inspection at production volume. Lumafield delivers CT as a unified hardware, cloud, and analytics system rather than a public developer API; this profile catalogs its public developer-adjacent surfaces (support/knowledge base, release notes, and an llms.txt documentation index) for the API Evangelist network.
image: https://app.lumafield.com/lumafield-og-img.jpg
layout: provider
modified: '2026-07-20'
name: Lumafield
nav: Providers
network: true
overview: 'Lumafield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Industrial CT, Inspection, and Hardware.


  Lumafield''s developer surface includes documentation, support, engineering blog, signup flow, changelog, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumafield/lumafield-2026-07-25T225655.png
security:
- kind: domain-security
  name: Lumafield Domain Security
  slug: lumafield-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lumafield
tags:
- Company
- Manufacturing
- Industrial CT
- Inspection
- Hardware
- Analysis
- Quality
- Computer Vision
website: https://www.lumafield.com
---
