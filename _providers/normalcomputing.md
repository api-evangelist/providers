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
  href: https://artifacts.apis.io/normalcomputing/llms/normalcomputing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/normalcomputing-llms.txt
- group: other
  href: https://artifacts.apis.io/normalcomputing/hosts/normalcomputing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/normalcomputing-hosts.yml
- group: other
  href: https://artifacts.apis.io/normalcomputing/vendors/normalcomputing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/normalcomputing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/normalcomputing/security/normalcomputing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normalcomputing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://normalcomputing.com
- group: company
  title: ''
  type: Blog
  url: https://normalcomputing.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/normal-computing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://normalcomputing.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://normalcomputing.com/privacy-policy
coverage:
  checked: '2026-12-17'
  detail: Provider's documentation site returns HTML shells and no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 0
    url: https://api.normalcomputing.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Normalcomputing is an AI inference hardware company developing energy‑efficient inference systems built on novel device physics. The firm offers servers and racks for long‑context workloads, focusing on compute‑in‑memory architectures to reduce data movement. Backed by $85M+ funding led by Samsung Catalyst, Normal Computing advances research in thermodynamic computing and AI hardware, providing solutions for high‑performance, low‑power AI workloads.
image: https://cdn.prod.website-files.com/67ae4a75c083dc1cf3edce9c/67ae95c4f2875d523034767e_Group%202147208918.jpg
layout: provider
modified: '2026-12-17'
name: Normalcomputing
nav: Providers
network: true
overview: 'Normalcomputing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hardware, Inference, Compute-in-Memory, and Energy-Efficient.


  Normalcomputing''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 13.2
      score: 10.3
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Normalcomputing Domain Security
  slug: normalcomputing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: normalcomputing
tags:
- Artificial Intelligence
- Hardware
- Inference
- Compute-in-Memory
- Energy-Efficient
website: https://normalcomputing.com
---
