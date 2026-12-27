---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: Evaluates Tesora actuarial worksheet functions (called from Excel as =TESORA.NAME(...)) server-side and returns results to the cell; documented by Tesora's privacy policy and terms as generally availa
  name: Tesora Compute API
  slug: tesora-compute-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://tesora.ai/security
- group: design
  href: https://artifacts.apis.io/tesora/conformance/tesora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesora-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tesora/llms/tesora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesora-llms.txt
- group: other
  href: https://artifacts.apis.io/tesora/hosts/tesora-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tesora-hosts.yml
- group: build
  href: https://artifacts.apis.io/tesora/integrations/tesora-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tesora-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://tesora.ai/guides/excel-rater-to-api
- group: auth
  href: https://artifacts.apis.io/tesora/security/tesora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tesora-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tesora/security/tesora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tesora.ai
- group: company
  title: ''
  type: Blog
  url: https://tesora.ai/blog
- group: company
  title: ''
  type: Blog
  url: https://tesoraai.substack.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tesora.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tesora.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://tesora.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tesora-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tesora-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tesora.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://tesora.ai/privacy
created: '2026-12-24'
description: Tesora is an AI actuarial workbench for property and casualty insurers, backed by Foundation Capital and Y Combinator (S25). Its agents ingest SERFF filings and loss data, rebuild competitor rate plans, turn Excel raters and filed manuals into versioned, tested rating models deployed behind per-customer callable pricing APIs, and run reserving and the quarterly close with a citation on every value. The platform is in closed beta for invited users and exposes a hosted MCP server per customer deployment for Claude and Codex; the Tesora Compute API (compute.tesora.ai) and its Excel add-in are generally available with a free account.
image: https://tesora.ai/logo.png
layout: provider
modified: '2026-12-24'
name: Tesora
nav: Providers
network: true
overview: 'Tesora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Actuarial, Artificial Intelligence, and Property and Casualty.


  Tesora''s developer surface includes documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Tesora Plans Pricing
  plan_count: 0
  slug: tesora-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Tesora Rate Limits
  slug: tesora-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 16.6
      score: 27.8
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tesora Domain Security
  slug: tesora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tesora Trust Center
  slug: tesora-trust-center
  summary_line: SOC 2 Type II
slug: tesora
tags:
- Company
- Insurance
- Actuarial
- Artificial Intelligence
- Property and Casualty
- Pricing
- reserving
- MCP
website: https://tesora.ai
---
