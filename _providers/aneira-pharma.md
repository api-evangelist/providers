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
- group: agent
  href: https://artifacts.apis.io/aneira-pharma/llms/aneira-pharma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aneira-pharma-llms.txt
- group: other
  href: https://artifacts.apis.io/aneira-pharma/hosts/aneira-pharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aneira-pharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/aneira-pharma/vendors/aneira-pharma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aneira-pharma-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aneira-pharma/security/aneira-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aneira-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aneirapharma.com
created: '2026-09-24'
description: Aneira Pharma is a biotechnology company focused on innovative hair growth therapies. Their flagship product ANR-001 combines minoxidil and latanoprost to stimulate thicker, longer, darker hair. The company seeks foreign clinical and commercial partners, holds patents in 58 countries, and is advancing clinical development with FDA‑approved imaging validation. Founded by pharma veterans, Aneira aims to bring dual‑action hair growth solutions to global markets.
layout: provider
modified: '2026-09-24'
name: Aneira Pharma
nav: Providers
network: true
overview: Aneira Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Hair Growth, Pharmaceuticals, and Clinical Trials.
random_paper: 22
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aneira-pharma/aneira-pharma-2026-10-11T094035.png
security:
- kind: domain-security
  name: Aneira Pharma Domain Security
  slug: aneira-pharma-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aneira-pharma
tags:
- Company
- Biotechnology
- Hair Growth
- Pharmaceuticals
- Clinical Trials
website: https://www.aneirapharma.com
---
