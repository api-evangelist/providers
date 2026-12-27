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
  href: https://artifacts.apis.io/fullpowerai/hosts/fullpowerai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fullpowerai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fullpower.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fullpower.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fullpower.com/news
- group: auth
  href: https://artifacts.apis.io/fullpowerai/security/fullpowerai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullpowerai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fullpower.com
coverage:
  checked: '2026-12-02'
  detail: Fullpower AI's website provides no public developer documentation or API reference.
  evidence:
  - status: 200
    url: https://fullpower.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Fullpower AI is a leading AI‑biosensing platform company offering real‑time, contactless health monitoring solutions. Their products include Sleeptracker‑AI, Clinical Trials platforms, Smart‑Bed AI, Assisted Living, and AIoT infrastructure. The company emphasizes AI‑driven sleep optimization, remote patient monitoring, and continuous biosensing, with ISO 42001 and ISO 27001 certifications and partnerships with Stanford Medicine and UCSF.
image: https://fullpower.com/assets/logos/fullpowerAI-biosensing-2024-1113.png
layout: provider
modified: '2026-12-02'
name: Fullpower AI
nav: Providers
network: true
overview: Fullpower AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Biosensing, Health Tech, Remote Monitoring, and Sleep.
random_paper: 34
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fullpowerai/fullpowerai-2026-12-08T211013.png
security:
- kind: domain-security
  name: Fullpower AI Domain Security
  slug: fullpowerai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fullpowerai
tags:
- Artificial Intelligence
- Biosensing
- Health Tech
- Remote Monitoring
- Sleep
website: https://fullpower.com
---
