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
  href: https://artifacts.apis.io/united-imaging-healthcare/hosts/united-imaging-healthcare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/united-imaging-healthcare-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.united-imaging.com/en/laws/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.united-imaging.com/en/laws/privacy-policy
- group: auth
  href: https://artifacts.apis.io/united-imaging-healthcare/security/united-imaging-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-imaging-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.united-imaging.com
coverage:
  checked: '2026-12-25'
  detail: Provider documentation pages return HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://portal.united-imaging.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: United Imaging Healthcare is a leading provider of advanced medical imaging, radiotherapy equipment, and life science instruments. The company develops high‑performance imaging solutions and intelligent digital platforms to improve diagnostic and treatment capabilities worldwide. It serves hospitals, research institutions, and healthcare providers with integrated hardware, software, and AI‑driven services, aiming to bring equal healthcare access for all.
layout: provider
modified: '2026-12-24'
name: United Imaging Healthcare
nav: Providers
network: true
overview: United Imaging Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Imaging, Radiotherapy, Life Sciences, and Healthcare.
random_paper: 32
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: United Imaging Healthcare Domain Security
  slug: united-imaging-healthcare-domain-security
  summary_line: TLSv1.2 · DMARC
slug: united-imaging-healthcare
tags:
- Company
- Medical Imaging
- Radiotherapy
- Life Sciences
- Healthcare
website: https://www.united-imaging.com
---
