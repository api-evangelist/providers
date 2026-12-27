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
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vessla.ai/
- group: auth
  href: https://artifacts.apis.io/vessla/security/vessla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vessla-trust-center.yml
- group: design
  href: https://artifacts.apis.io/vessla/conformance/vessla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vessla-conformance.yml
- group: other
  href: https://artifacts.apis.io/vessla/hosts/vessla-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vessla-hosts.yml
- group: build
  href: https://artifacts.apis.io/vessla/integrations/vessla-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vessla-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/vessla/security/vessla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vessla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vessla.ai
- group: operate
  title: ''
  type: Support
  url: https://vessla.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vessla.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vessla.ai/legal/terms-conditions
- group: operate
  title: ''
  type: Contact
  url: https://vessla.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vesslaai/home/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vessla.ai/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.vessla.ai/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://trust.vessla.ai/
coverage:
  checked: '2026-12-24'
  detail: vessla.ai is a Framer marketing site for an agentic property-operations platform sold by demo and pilot; its sitemap lists no docs, API reference or developer pages (the only "developer" URL is a System Developer job posting), and no OpenAPI, GraphQL, MCP, agent card or llms.txt answered on vessla.ai, api.vessla.ai or trust.vessla.ai.
  evidence:
  - status: 200
    url: https://vessla.ai/sitemap_en.xml
  - status: 200
    url: https://vessla.ai/careers/developer
  - status: 404
    url: https://vessla.ai/llms.txt
  - status: 200
    url: https://trust.vessla.ai/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vessla (Kaorad Technology AB) is a Stockholm-based startup building an agentic operating system for property operations. Its AI agents work on top of a customer's existing property management, ERP, CRM, email and document systems to handle tenant cases, repairs, inspections, invoice checks and lease renewals, with every outgoing action held for human approval. Customer data is stored and processed in the EU and the company states ISO 27001 certification. Vessla publishes no public API or developer program; it is sold through demos and pilots. Backed by Seedcamp.
image: https://framerusercontent.com/assets/c4tNrNJX1kwprNUVd8nLFTBb0.png
layout: provider
modified: '2026-12-24'
name: Vessla
nav: Providers
network: true
overview: 'Vessla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, AI Agents, and Lease Management.


  Vessla''s developer surface includes support and 14 more developer resources.'
plans:
- name: Vessla Plans Pricing
  plan_count: 0
  slug: vessla-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 13.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 39.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vessla Domain Security
  slug: vessla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vessla Trust Center
  slug: vessla-trust-center
  summary_line: ISO 27001:2022
slug: vessla
tags:
- Property Management
- AI Agents
- Lease Management
website: https://vessla.ai
---
