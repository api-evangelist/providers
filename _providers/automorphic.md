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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/automorphic/hosts/automorphic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/automorphic-hosts.yml
- group: other
  href: https://artifacts.apis.io/automorphic/vendors/automorphic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/automorphic-vendors.yml
- group: build
  href: https://artifacts.apis.io/automorphic/packages/automorphic-packages.yml
  title: ''
  type: SDKs
  url: packages/automorphic-packages.yml
- group: build
  href: https://artifacts.apis.io/automorphic/packages/automorphic-packages.yml
  title: ''
  type: Packages
  url: packages/automorphic-packages.yml
- group: auth
  href: https://artifacts.apis.io/automorphic/security/automorphic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/automorphic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://automorphic.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/automorphic-ai
coverage:
  checked: '2026-12-09'
  detail: automorphic.ai is a one-page private-beta signup with no docs, pricing or llms.txt, and api.automorphic.ai, the host its 2023-24 open-source Aegis and Trex Python clients call, answers Cloudflare 521 (origin down).
  evidence:
  - status: 200
    url: https://automorphic.ai/
  - status: 521
    url: https://api.automorphic.ai/
  - status: 404
    url: https://automorphic.ai/docs
  - status: 404
    url: https://automorphic.ai/llms.txt
  - status: 200
    url: https://github.com/automorphic-ai
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Automorphic, Inc. is a San Francisco AI startup (Y Combinator Summer 2023) building self-maintaining language models: its site describes ''models maintaining models'' and treats a deployed model as a training corpus, and the company is running a private beta. It earlier published open-source Python clients for two hosted APIs, Aegis (a self-hardening firewall for LLMs against prompt injection, PII leakage and toxic output) and Trex (structured JSON, regex and grammar-constrained LLM output), whose API host is no longer reachable.'
image: https://automorphic.ai/og.png
layout: provider
modified: '2026-12-09'
name: Automorphic
nav: Providers
network: true
overview: Automorphic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Fine-Tuning, and LLM Security.
plans:
- name: Automorphic Plans Pricing
  plan_count: 0
  slug: automorphic-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Automorphic Rate Limits
  slug: automorphic-rate-limits
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Automorphic Domain Security
  slug: automorphic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: automorphic
tags:
- Company
- Artificial Intelligence
- LLM
- Fine-Tuning
- LLM Security
- Structured Output
- Machine Learning
website: https://automorphic.ai/
---
