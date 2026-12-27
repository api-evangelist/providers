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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://rung.guru/terms#security
- group: auth
  href: https://artifacts.apis.io/rung-guru/well-known/rung-guru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rung-guru-security.txt
- group: agent
  href: https://artifacts.apis.io/rung-guru/well-known/rung-guru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rung-guru-well-known.yml
- group: other
  href: https://artifacts.apis.io/rung-guru/hosts/rung-guru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rung-guru-hosts.yml
- group: other
  href: https://artifacts.apis.io/rung-guru/vendors/rung-guru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rung-guru-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://rung.guru/status
- group: other
  title: ''
  type: Leadership
  url: https://rung.guru/jobs/management
- group: auth
  href: https://artifacts.apis.io/rung-guru/security/rung-guru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rung-guru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rung-guru/security/rung-guru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rung-guru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rung.guru/
- group: docs
  title: ''
  type: Documentation
  url: https://rung.guru/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rung.guru/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rung.guru/terms
- group: operate
  title: ''
  type: Contact
  url: https://rung.guru/contact
created: '2026-11-24'
description: Rung Guru is a free, phone‑first resume builder that helps individuals turn real work experience into polished resumes without requiring sign‑up or payment. It offers AI‑guided suggestions, occupation data, and tools for creating cover letters, catering to job seekers, career changers, veterans, and gig workers. The service runs on browsers, storing drafts locally, and only sends minimal data to AI providers for processing.
image: https://rung.guru/rung/images/og.png
layout: provider
modified: '2026-11-24'
name: Rung Guru
nav: Providers
network: true
overview: 'Rung Guru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Resume Builder, Artificial Intelligence, Careers, Job Search, and Free.


  Rung Guru''s developer surface includes documentation and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rung Guru Domain Security
  slug: rung-guru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rung Guru Vulnerability Disclosure
  slug: rung-guru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rung-guru
tags:
- Resume Builder
- Artificial Intelligence
- Careers
- Job Search
- Free
website: https://rung.guru/
---
