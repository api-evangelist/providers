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
  href: https://artifacts.apis.io/wiaacademy-com/hosts/wiaacademy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wiaacademy-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wiaacademy-com/security/wiaacademy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiaacademy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiaacademy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wiaacademy.com/courses
- group: commercial
  title: ''
  type: Pricing
  url: https://wiaacademy.com/courses
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wiaacademy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wiaacademy.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://login.wiaacademy.com/mcp
  - status: 200
    url: https://wiaacademy.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: WIA Academy is a lifelong education platform offering certification courses in emerging technologies such as blockchain, AI, metaverse, quantum computing, and ESG. It provides online video lectures, AI‑assisted learning tools, and computer‑based testing (CBT) with instant results. The academy operates a network of physical education centers across Korea and delivers internationally recognized credentials for the 4th Industrial Revolution.
image: https://www.thekorean.today/wp-content/uploads/og-family/wiaacademy.com.png
layout: provider
modified: '2026-11-28'
name: WIA Academy
nav: Providers
network: true
overview: 'WIA Academy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Certification, Blockchain, Artificial Intelligence, and Metaverse.


  WIA Academy''s developer surface includes documentation, pricing, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WIA Academy Domain Security
  slug: wiaacademy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wiaacademy-com
tags:
- Education
- Certification
- Blockchain
- Artificial Intelligence
- Metaverse
- Quantum Computing
- ESG
website: https://wiaacademy.com/
---
