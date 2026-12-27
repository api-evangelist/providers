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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/atira/integrations/atira-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/atira-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://atira.ai/security
- group: design
  href: https://artifacts.apis.io/atira/conformance/atira-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atira-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atira/llms/atira-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atira-llms.txt
- group: other
  href: https://artifacts.apis.io/atira/hosts/atira-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atira-hosts.yml
- group: other
  href: https://artifacts.apis.io/atira/vendors/atira-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atira-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://atira.ai/security
- group: auth
  href: https://artifacts.apis.io/atira/security/atira-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atira-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atira/security/atira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atira.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atira.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atira.ai/legal/terms
- group: company
  title: ''
  type: Newsroom
  url: https://atira.ai/news
- group: start
  title: ''
  type: Login
  url: https://app.atira.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atira-ai/
coverage:
  checked: '2026-12-09'
  detail: Atira sells its RFQ/quotation agent platform by demo only; atira.ai and its llms.txt document native CRM/ERP integrations but no public API, SDK or MCP server, and app.atira.ai redirects to a sign-in page.
  evidence:
  - status: 200
    url: https://atira.ai/llms.txt
  - status: 200
    url: https://app.atira.ai/
  - status: 200
    url: https://atira.ai/book-a-demo
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Atira provides a multi‑agent AI platform that automates technical sales processes for industrial B2B companies. Its agents extract and classify requirements from inbound documents, detect red‑flags, generate technical and commercial documentation, and integrate with configurators and ERP systems to support bid/no‑bid decisions and pricing. The service is aimed at manufacturers, energy and infrastructure firms, defense and aerospace, and other complex‑product suppliers.
image: https://cdn.prod.website-files.com/6a29851d846c6d7227110178/6a60b36b050526c1764ad810_atira-og-image-1200x630.png
layout: provider
modified: '2026-12-09'
name: Atira
nav: Providers
network: true
overview: Atira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial B2B, AI Orchestration, Requirement Extraction, Bid Management, and Document Generation.
plans:
- name: Atira Plans Pricing
  plan_count: 0
  slug: atira-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Atira Rate Limits
  slug: atira-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 18.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Atira Domain Security
  slug: atira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Atira Trust Center
  slug: atira-trust-center
  summary_line: ISO 27001, GDPR
slug: atira
tags:
- Industrial B2B
- AI Orchestration
- Requirement Extraction
- Bid Management
- Document Generation
- Knowledge Management
website: https://atira.ai/
---
