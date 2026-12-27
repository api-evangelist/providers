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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/scienceshot-com/llms/scienceshot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scienceshot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scienceshot-com/well-known/scienceshot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scienceshot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scienceshot-com/hosts/scienceshot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scienceshot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scienceshot-com/vendors/scienceshot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scienceshot-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scienceshot.com/privacy-policy-2
- group: auth
  href: https://artifacts.apis.io/scienceshot-com/security/scienceshot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scienceshot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scienceshot.com/
coverage:
  checked: '2026-11-24'
  detail: The provider's MCP endpoint returned HTTP 405, and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 405
    url: https://scienceshot.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScienceShot provides curated articles, calculators and resources on quantum physics, semiconductors, electronics and photonics, helping engineers and researchers understand how matter, charge and light behave at the device scale. The platform aggregates sourced content and offers tools for exploring advanced scientific topics.
image: https://scienceshot.com/wp-content/uploads/2026/11/scienceshot-social-20261106b.png
layout: provider
modified: '2026-11-23'
name: ScienceShot
nav: Providers
network: true
overview: ScienceShot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Science, Quantum, Semiconductors, Electronics, and Photonics.
random_paper: 20
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScienceShot Domain Security
  slug: scienceshot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scienceshot-com
tags:
- Science
- Quantum
- Semiconductors
- Electronics
- Photonics
- Education
website: https://scienceshot.com/
---
