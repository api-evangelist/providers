---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: OPC Suite Agentic Access
  operation_count: 85
  slug: myopc-io-agentic-access
  summary_line: 85 operations · 51 acting
api_count: 1
apis:
- baseURL: https://www.myopc.io
  baseurl_source: declared
  description: Invoices and expense claims.
  name: OPC Suite Accounting API
  slug: myopc-io-accounting-api
- baseURL: https://www.myopc.io
  baseurl_source: declared
  description: Contacts, leads, deals, activities and notes.
  name: OPC Suite CRM API
  slug: myopc-io-crm-api
- baseURL: https://www.myopc.io
  baseurl_source: declared
  description: Employees, leave and payroll.
  name: OPC Suite HR API
  slug: myopc-io-hr-api
- baseURL: https://www.myopc.io
  baseurl_source: declared
  description: Products, stock, suppliers and purchasing.
  name: OPC Suite Inventory API
  slug: myopc-io-inventory-api
- baseURL: https://www.myopc.io
  baseurl_source: declared
  description: Quotations and sales orders.
  name: OPC Suite Sales API
  slug: myopc-io-sales-api
- baseURL: https://www.myopc.io
  baseurl_source: declared
  description: Projects, documents and agent tasks.
  name: OPC Suite Work API
  slug: myopc-io-work-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/myopc-io/capabilities/myopc-io-capability-edges.yml
  title: OPC Suite Business Capability Map
  type: CapabilityMap
  url: capabilities/myopc-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myopc-io/agentic-access/myopc-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myopc-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myopc-io/rules/myopc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/myopc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/myopc-io/vocabulary/myopc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myopc-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/myopc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myopc-io/errors/myopc-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myopc-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myopc-io/conformance/myopc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myopc-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myopc-io/llms/myopc-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myopc-io-llms.txt
- group: other
  href: https://artifacts.apis.io/myopc-io/a2a/myopc-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myopc-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/myopc-io/well-known/myopc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myopc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/myopc-io/hosts/myopc-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myopc-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/myopc-io/vendors/myopc-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myopc-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.myopc.io/register
- group: auth
  href: https://artifacts.apis.io/myopc-io/scopes/myopc-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/myopc-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/myopc-io/authentication/myopc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myopc-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myopc-io/security/myopc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myopc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myopc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://myopc.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://myopc.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myopc.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myopc.io/privacy
created: '2026-11-18'
description: OPC Suite is an AI‑powered ERP, CRM and business management platform offered by TSA AI Solution Advisory (M) Sdn Bhd. It provides modules for CRM, inventory, accounting, HR, payroll, tax compliance and more, all integrated with a Model Context Protocol (MCP) server and BYOK support for major AI providers. The platform targets small to medium businesses worldwide, offering a 7‑day free trial and transparent pricing starting at $8 per user per month.
image: https://www.myopc.io/opengraph-image?e42d4d2aab1a1cae
layout: provider
modified: '2026-11-18'
name: OPC Suite
nav: Providers
network: true
overview: 'OPC Suite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounting API, CRM API, HR API, and 3 more. Tagged areas include ERP, CRM, Artificial Intelligence, Business Management, and Software-as-a-Service.


  The OPC Suite catalog on APIs.io includes 1 Spectral governance ruleset.


  OPC Suite''s developer surface includes signup flow, authentication, documentation, pricing, and 17 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: OPC Suite API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: myopc-io-rules
scopes:
- name: OPC Suite Scopes
  scope_count: 34
  slug: myopc-io-scopes
  summary_line: 34 scopes · authorizationCode
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OPC Suite Authentication
  slug: myopc-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OPC Suite Domain Security
  slug: myopc-io-domain-security
  summary_line: TLSv1.3
slug: myopc-io
tags:
- ERP
- CRM
- Artificial Intelligence
- Business Management
- Software-as-a-Service
website: https://myopc.io/
---
