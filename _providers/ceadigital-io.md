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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: CEA Digital Agentic Access
  operation_count: 12
  slug: ceadigital-io-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 3
apis:
- description: Remote streamable-http MCP servers CEA Digital registered in the official MCP Registry, including Clean Web Grounding & Token-Efficient Markdown Synthesis and public-data gateways for SEC EDGAR, FDIC,
  name: CEA Digital MCP Servers
  slug: mcp
- baseURL: https://ceadigital.io
  baseurl_source: declared
  description: The Billing API from CEA Digital, for billing.
  name: CEA Digital Billing API
  slug: ceadigital-io-billing-api
- baseURL: https://ceadigital.io
  baseurl_source: declared
  description: The Health API from CEA Digital, for health.
  name: CEA Digital Health API
  slug: ceadigital-io-health-api
- baseURL: https://ceadigital.io
  baseurl_source: declared
  description: The Tools API from CEA Digital, for tools.
  name: CEA Digital Tools API
  slug: ceadigital-io-tools-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/ceadigital-io/agentic-access/ceadigital-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ceadigital-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ceadigital-io/plans/ceadigital-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ceadigital-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ceadigital-io/rules/ceadigital-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ceadigital-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/ceadigital-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ceadigital-io/conventions/ceadigital-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ceadigital-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ceadigital-io/errors/ceadigital-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ceadigital-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ceadigital-io/conformance/ceadigital-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ceadigital-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ceadigital-io/llms/ceadigital-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ceadigital-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ceadigital-io/mcp/ceadigital-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ceadigital-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ceadigital-io/hosts/ceadigital-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ceadigital-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ceadigital-io/integrations/ceadigital-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ceadigital-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ceadigital-io/vendors/ceadigital-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ceadigital-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ceadigital-io/packages/ceadigital-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ceadigital-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ceadigital-io/packages/ceadigital-io-packages.yml
  title: ''
  type: Packages
  url: packages/ceadigital-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ceadigital-io/authentication/ceadigital-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ceadigital-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ceadigital-io/security/ceadigital-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceadigital-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ceadigital.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ceadigital.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ceadigital.io/terms
- group: docs
  title: ''
  type: Documentation
  url: https://ceadigital.io/tools
- group: start
  title: ''
  type: Login
  url: https://ceadigital.io/portal
- group: commercial
  title: ''
  type: Pricing
  url: https://ceadigital.io/tools
- group: build
  title: ''
  type: Postman
  url: https://ceadigital.io/templates/postman-collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ceadigital.io/privacy
created: '2026-12-24'
description: CEA Digital builds custom websites and accompanying operations software for small service businesses. The company delivers an integrated front‑end website on the client’s domain and a back‑office app that manages customers, schedules, crews, jobs, and invoices. It also provides monthly hosting, updates, backups, and ongoing support, and can connect to existing tools such as QuickBooks, Stripe, and Google Calendar.
image: https://ceadigital.io/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at ceadigital.io over streamable HTTP requiring an API key.
  name: CEA Digital MCP servers
  slug: io-ceadigital-b2a-fulfillment-factory
modified: '2026-12-24'
name: CEA Digital
nav: Providers
network: true
overview: 'CEA Digital publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Health API, Tools API, and 1 more. Tagged areas include Websites, Operations apps, Small service businesses, Field & lawn crews, and Legal & advisory.


  The CEA Digital catalog on APIs.io includes 1 Spectral governance ruleset.


  CEA Digital''s developer surface includes authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: CEA Digital Plans Pricing
  plan_count: 4
  slug: ceadigital-io-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: CEA Digital API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: ceadigital-io-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.75
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 49.2
    developer_ergonomics: 34.3
    discoverability: 80.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CEA Digital Authentication
  slug: ceadigital-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CEA Digital Domain Security
  slug: ceadigital-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: free-preview-then-enrich
  slug: ceadigital-io-free-preview-then-enrich
  url: https://artifacts.apis.io/ceadigital-io/skills/ceadigital-io-free-preview-then-enrich.md
slug: ceadigital-io
tags:
- Websites
- Operations apps
- Small service businesses
- Field & lawn crews
- Legal & advisory
- Appointment studios
- Multi‑Site Operations
website: https://ceadigital.io/
---
