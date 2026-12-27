---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted MCP access to a company's single-tenant Zaz OS instance. Claude, ChatGPT and Cowork connect as a connector with company login; Cursor and Codex use a personal token. Each app exposes intent-nam
  name: Zaz OS Agents and MCP
  slug: zaz-os-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/zaz-os/plans/zaz-os-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zaz-os-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/zaz-os/security/zaz-os-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zaz-os-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zaz-os/authentication/zaz-os-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zaz-os-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zaz-os/llms/zaz-os-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaz-os-llms.txt
- group: auth
  href: https://artifacts.apis.io/zaz-os/well-known/zaz-os-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zaz-os-security.txt
- group: agent
  href: https://artifacts.apis.io/zaz-os/well-known/zaz-os-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaz-os-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaz-os/hosts/zaz-os-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zaz-os-hosts.yml
- group: build
  href: https://artifacts.apis.io/zaz-os/integrations/zaz-os-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zaz-os-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/zaz-os/security/zaz-os-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zaz-os-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zaz-os/security/zaz-os-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaz-os-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zazos.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zazos.com/legal/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zazos.com/legal/termos-e-condicoes-gerais-de-uso
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zazos.com/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.zazos.com/en/how-it-works
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zazos.com/en/legal/politica-de-privacidade
- group: other
  title: ''
  type: DataResidency
  url: https://www.zazos.com/legal/programa-de-seguranca-da-zazos
created: '2026-12-24'
description: 'Zaz OS (zaz⚡️os, by Zazos) is a Brazilian business management operating system: a store of ready-made apps for HR, people, finance and operations (expenses, performance reviews, onboarding, recruiting, benefits, helpdesk, OKRs and more) running on one single-tenant database per customer, with AI that extends existing apps or builds new ones. Companies can connect Claude, ChatGPT, Cursor or Codex to their instance over a hosted MCP server that acts with the requesting user''s permissions, and a keyed API with signed notifications serves non-AI systems. Backed by Y Combinator and Norte Ventures.'
image: https://www.zazos.com/og/default.png
layout: provider
modified: '2026-12-24'
name: Zaz OS
nav: Providers
network: true
overview: 'Zaz OS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Operating System, Human Resources, Finance, and Artificial Intelligence.


  Zaz OS''s developer surface includes authentication, pricing, documentation, and 14 more developer resources.'
plans:
- name: Zaz OS Plans Pricing
  plan_count: 5
  slug: zaz-os-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Zaz OS Rate Limits
  slug: zaz-os-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 18.8
      score: 31.4
      weight: 0.15
    base: 23.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zaz OS Authentication
  slug: zaz-os-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Zaz OS Domain Security
  slug: zaz-os-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zaz OS Vulnerability Disclosure
  slug: zaz-os-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zaz-os
tags:
- Software-as-a-Service
- Operating System
- Human Resources
- Finance
- Artificial Intelligence
- App Store
- MCP
- Brazil
- No-Code
website: https://www.zazos.com/
---
