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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/evidencecare/llms/evidencecare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evidencecare-llms.txt
- group: agent
  href: https://artifacts.apis.io/evidencecare/well-known/evidencecare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evidencecare-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidence.care/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://evidence.care/category/articles/news/
- group: other
  title: ''
  type: Leadership
  url: https://evidence.care/team/
- group: other
  href: https://artifacts.apis.io/evidencecare/hosts/evidencecare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evidencecare-hosts.yml
- group: other
  href: https://artifacts.apis.io/evidencecare/vendors/evidencecare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/evidencecare-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evidencecare/security/evidencecare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidencecare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evidence.care/
created: '2026-12-01'
description: EvidenceCare provides an AI‑enabled clinical decision support platform for hospitals and health systems. The BetterCare Platform™ integrates with electronic health records and includes products such as AdmissionCare® for real‑time bed status, CareGauge® for utilization and cost data, CareInsights™ for clinical variation feedback, and CareIntelligence™ for analytics. The solutions aim to improve clinical workflows, patient care, and hospital margins.
image: https://evidence.care/wp-content/uploads/2021/08/new-hero-2-scaled.jpg
layout: provider
modified: '2026-12-01'
name: Evidencecare
nav: Providers
network: true
overview: Evidencecare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Decision Support, Hospital Software, and Healthcare Analytics.
random_paper: 6
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evidencecare Domain Security
  slug: evidencecare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evidencecare
tags:
- Clinical Decision Support
- Hospital Software
- Healthcare Analytics
website: https://evidence.care/
---
