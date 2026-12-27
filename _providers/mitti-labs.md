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
api_count: 1
apis:
- description: API for Mitti Labs platform (no public machine‑readable spec discovered)
  name: Mitti Labs API
  slug: mitti-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mitti-labs/llms/mitti-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mitti-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/mitti-labs/hosts/mitti-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mitti-labs-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mittilabs.earth/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mittilabs.earth/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mittilabs.earth/news
- group: auth
  href: https://artifacts.apis.io/mitti-labs/security/mitti-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitti-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mittilabs.earth/
created: '2026-12-21'
description: Mitti Labs combines satellite technology, AI and ground operations to permanently reduce methane emissions from rice farming. Their platform monitors rice paddies, quantifies emissions, and enables carbon credit generation, helping farmers adopt climate‑smart practices while delivering transparent data to stakeholders and investors.
image: https://framerusercontent.com/assets/vMozvhF9LLbWfJQ349w9AcK8lA.png
layout: provider
modified: '2026-12-21'
name: Mitti Labs
nav: Providers
network: true
overview: Mitti Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Credits, Methane Reduction, Climate Tech, and Sustainability.
random_paper: 14
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mitti Labs Domain Security
  slug: mitti-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mitti-labs
tags:
- Carbon Credits
- Methane Reduction
- Climate Tech
- Sustainability
website: https://www.mittilabs.earth/
---
