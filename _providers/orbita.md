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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://orbita.ai/trust-center/
- group: other
  href: https://artifacts.apis.io/orbita/hosts/orbita-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbita-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbita/vendors/orbita-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbita-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbita.ai/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orbita.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbita.ai/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://orbita.ai/team/
- group: company
  title: ''
  type: Blog
  url: https://blog.orbita.ai/
- group: auth
  href: https://artifacts.apis.io/orbita/security/orbita-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orbita-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/orbita/security/orbita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbita-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbita.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.orbita.ai/mcp
  - status: 403
    url: https://go.orbita.ai/mcp
  - status: 403
    url: https://status.orbita.ai/mcp
  - status: 200
    url: https://orbita.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Orbita provides AI‑powered patient engagement solutions, delivering virtual assistants that educate, support, and communicate with patients throughout their care journey. The platform automates interactions via web, mobile, and voice channels, improving outcomes, reducing staff workload, and increasing patient throughput. Orbita is now part of Carenet Health, expanding its healthcare engagement capabilities.
layout: provider
modified: '2026-12-17'
name: Orbita
nav: Providers
network: true
overview: 'Orbita is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Patient Engagement, Virtual Assistant, and Conversational AI.


  Orbita''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 12.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbita Domain Security
  slug: orbita-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Orbita Trust Center
  slug: orbita-trust-center
  summary_line: SOC 2, HIPAA
slug: orbita
tags:
- Healthcare
- Artificial Intelligence
- Patient Engagement
- Virtual Assistant
- Conversational AI
- Company
website: https://orbita.ai/
---
