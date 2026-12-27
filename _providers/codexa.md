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
  href: https://artifacts.apis.io/codexa/llms/codexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codexa-llms.txt
- group: other
  href: https://artifacts.apis.io/codexa/hosts/codexa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codexa-hosts.yml
- group: other
  href: https://artifacts.apis.io/codexa/vendors/codexa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codexa-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codexa/security/codexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codexa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codexa.com.br
- group: company
  title: ''
  type: Blog
  url: https://blog.codexa.com.br
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codexa-comex-e-cambio/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/codexacomex
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codexa.com.br/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codexa.com.br/termos-de-uso
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.com.br/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Codexa provides an AI-powered platform for foreign trade, offering financial, customs, and tax services to industries. The solution integrates payments, currency exchange, stablecoins, and regulatory compliance, automating document processing, classification, and approvals. It targets manufacturers, retailers, logistics, and other sectors needing end‑to‑end trade automation, with features like AI agents for finance, customs, and tax, plus secure governance and ISO‑27001 compliance.
image: https://codexa.com.br/codexa-logo-full.png
layout: provider
modified: '2026-12-14'
name: Codexa
nav: Providers
network: true
overview: 'Codexa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tax and Supply Chain.


  Codexa''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Codexa Domain Security
  slug: codexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codexa
tags:
- Tax
- Supply Chain
website: https://codexa.com.br
---
