---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/concertocare/security/concertocare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concertocare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://concertocare.com
- group: company
  title: ''
  type: Blog
  url: https://concertocare.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://concertocare.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://concertocare.com/get-in-touch?iam=general
- group: auth
  title: ''
  type: Compliance
  url: https://concertocare.com
- group: company
  title: ''
  type: Careers
  url: https://concertocare.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/concertocare
- group: other
  href: https://artifacts.apis.io/concertocare/privacy/concertocare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concertocare-privacy-policy.yml
created: '2026-07-17'
description: ConcertoCare is a value-based healthcare provider delivering coordinated, in-home and virtual medical care to Medicare-eligible seniors and adults with complex, chronic, and behavioral health needs. Its interdisciplinary care teams of physicians, nurse practitioners, pharmacists, and social workers deliver house calls, medication management, behavioral and social health support, transportation and nutritional assistance, caregiver support, and advanced care and palliative planning, coordinating with a member's existing doctors and benefit plans. The company operates as a SOC 2 Type II and HITRUST CSF certified organization and is a portfolio company of Obvious Ventures. It has no public API or developer program at this time; this profile is maintained in the API Evangelist network as a company record.
image: https://concertocare.com/apple-touch-icon.png
layout: provider
modified: '2026-07-18'
name: ConcertoCare
nav: Providers
network: true
overview: 'ConcertoCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Senior Care, and Primary Care.


  ConcertoCare''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concertocare/concertocare-2026-07-25T210218.png
security:
- kind: domain-security
  name: ConcertoCare Domain Security
  slug: concertocare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: concertocare
tags:
- Company
- Healthcare
- Home Care
- Senior Care
- Primary Care
- Value-Based Care
- Medicare
- Palliative Care
- Telehealth
website: https://concertocare.com
---
