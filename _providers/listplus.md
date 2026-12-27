---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Check, complete and find B2B contacts and companies.
  name: ListPlus API
  slug: listplus-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/listplus/plans/listplus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listplus-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/listplus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://listplus.ai/en/trust
- group: design
  href: https://artifacts.apis.io/listplus/conformance/listplus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listplus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listplus/llms/listplus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listplus-llms.txt
- group: agent
  href: https://artifacts.apis.io/listplus/mcp/listplus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listplus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/listplus/well-known/listplus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listplus-well-known.yml
- group: other
  href: https://artifacts.apis.io/listplus/hosts/listplus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/listplus/vendors/listplus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listplus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://listplus.ai/en/terms
- group: operate
  title: ''
  type: Support
  url: https://listplus.ai/en/help
- group: auth
  title: ''
  type: Security
  url: https://listplus.ai/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://listplus.ai/en/privacy
- group: start
  title: ''
  type: Login
  url: https://listplus.ai/login
- group: company
  title: ''
  type: Blog
  url: https://listplus.ai/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://listplus.ai/en/help/plans-credits-billing/plans-and-pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://listplus.ai/en/help/getting-started/what-is-listplus
- group: docs
  title: ''
  type: APIReference
  url: https://listplus.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/listplus/security/listplus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/listplus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/listplus/security/listplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listplus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://listplus.ai/en/
created: '2026-11-11'
description: ListPlus provides a B2B data platform that helps users find, verify, and enrich company and contact information. It offers over 100 data quality checks, enrichment capabilities, AI‑driven research, and integrations with CRM and sales tools. Users can import lists, run automated checks, and enhance records with accurate contact details, all hosted in the EU for compliance.
image: https://listplus.ai/images/website/og/home-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at listplus.ai.
  name: ListPlus MCP Server
  slug: listplus-mcp-yml
modified: '2026-11-11'
name: ListPlus
nav: Providers
network: true
overview: 'ListPlus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Data Enrichment, Contact Data, Artificial Intelligence, and CRM.


  ListPlus'' developer surface includes support, engineering blog, pricing, getting-started guide, API reference, documentation, and 16 more developer resources.'
plans:
- name: ListPlus Plans Pricing
  plan_count: 2
  slug: listplus-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 32.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.31
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 91.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listplus/listplus-2026-12-08T224925.png
security:
- kind: domain-security
  name: ListPlus Domain Security
  slug: listplus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ListPlus Trust Center
  slug: listplus-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: enrich-records
  slug: listplus-enrich
  url: https://artifacts.apis.io/listplus/skills/listplus-enrich.md
slug: listplus
tags:
- B2B
- Data Enrichment
- Contact Data
- Artificial Intelligence
- CRM
website: https://listplus.ai/
---
