---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Just Domain Agentic Access
  operation_count: 55
  slug: justdomain-ai-agentic-access
  summary_line: 55 operations · 28 acting
api_count: 1
apis:
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Attribution API from Just Domain — 1 operation(s) for attribution.
  name: Just Domain Attribution API
  slug: justdomain-ai-attribution-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Billing API from Just Domain — 1 operation(s) for billing.
  name: Just Domain Billing API
  slug: justdomain-ai-billing-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Buy Domain API from Just Domain — 1 operation(s) for buy domain.
  name: Just Domain Buy Domain API
  slug: justdomain-ai-buy-domain-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Email Verification API from Just Domain — 6 operation(s) for email verification.
  name: Just Domain Email Verification API
  slug: justdomain-ai-email-verification-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Healthz API from Just Domain — 2 operation(s) for healthz.
  name: Just Domain Healthz API
  slug: justdomain-ai-healthz-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Llms.txt API from Just Domain — 1 operation(s) for llms.txt.
  name: Just Domain Llms.txt API
  slug: justdomain-ai-llms-txt-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Orders API from Just Domain — 20 operation(s) for orders.
  name: Just Domain Orders API
  slug: justdomain-ai-orders-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Readyz API from Just Domain — 1 operation(s) for readyz.
  name: Just Domain Readyz API
  slug: justdomain-ai-readyz-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Robots.txt API from Just Domain — 1 operation(s) for robots.txt.
  name: Just Domain Robots.txt API
  slug: justdomain-ai-robots-txt-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Search API from Just Domain — 1 operation(s) for search.
  name: Just Domain Search API
  slug: justdomain-ai-search-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Tlds API from Just Domain — 2 operation(s) for tlds.
  name: Just Domain Tlds API
  slug: justdomain-ai-tlds-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Transfer API from Just Domain — 2 operation(s) for transfer.
  name: Just Domain Transfer API
  slug: justdomain-ai-transfer-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The Transfer In API from Just Domain — 4 operation(s) for transfer in.
  name: Just Domain Transfer In API
  slug: justdomain-ai-transfer-in-api
- baseURL: https://mcp.justdomain.ai
  baseurl_source: declared
  description: The .well Known API from Just Domain — 7 operation(s) for .well known.
  name: Just Domain .well Known API
  slug: justdomain-ai-well-known-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/justdomain-ai/agentic-access/justdomain-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justdomain-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/justdomain-ai/plans/justdomain-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justdomain-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/rules/justdomain-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/justdomain-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/json-ld/justdomain-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justdomain-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/justdomain-ai/vocabulary/justdomain-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justdomain-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justdomain-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/data-model/justdomain-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justdomain-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/conventions/justdomain-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justdomain-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/conventions/justdomain-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justdomain-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/errors/justdomain-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justdomain-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justdomain-ai/conformance/justdomain-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justdomain-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justdomain-ai/llms/justdomain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justdomain-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/justdomain-ai/mcp/justdomain-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justdomain-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/justdomain-ai/well-known/justdomain-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/justdomain-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/justdomain-ai/well-known/justdomain-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justdomain-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/justdomain-ai/hosts/justdomain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justdomain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/justdomain-ai/vendors/justdomain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justdomain-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://justdomain.ai/security
- group: start
  title: ''
  type: Login
  url: https://justdomain.ai/login
- group: auth
  href: https://artifacts.apis.io/justdomain-ai/security/justdomain-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/justdomain-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/justdomain-ai/security/justdomain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justdomain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justdomain.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://justdomain.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://justdomain.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justdomain.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justdomain.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://justdomain.ai/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://justdomain.ai/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Just Domain is an AI‑enhanced domain registrar that lets businesses and AI agents search, register, and manage domain names with built‑in DNS management and WHOIS privacy. The service offers read‑only tools for availability checks, transfer feasibility, and trademark verification, all accessible via AI assistants like Claude, ChatGPT, and Cursor. It emphasizes a self‑serve experience without hidden fees, auto‑renew traps, or bundled upsells, providing transparent pricing and full control over domain settings.
image: https://justdomain.ai/opengraph-image?977936722954a538
json_schemas:
- name: OrderDetailResponse
  property_count: 23
  slug: justdomain-ai-order-detail-response
- name: RenewalPriceChangeResponse
  property_count: 14
  slug: justdomain-ai-renewal-price-change-response
- name: RenewalStatusResponse
  property_count: 12
  slug: justdomain-ai-renewal-status-response
- name: SearchResponse
  property_count: 8
  slug: justdomain-ai-search-response
- name: TransferInRequest
  property_count: 10
  slug: justdomain-ai-transfer-in-request
- name: TransferPrecheckResponse
  property_count: 14
  slug: justdomain-ai-transfer-precheck-response
jsonld:
- class_count: 70
  name: Justdomain Ai Context
  property_count: 217
  slug: justdomain-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at justdomain.ai.
  name: Just Domain MCP Server
  slug: justdomain-ai-mcp-yml
modified: '2026-11-13'
name: Just Domain
nav: Providers
network: true
overview: 'Just Domain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Attribution API, Billing API, Buy Domain API, and 11 more. Tagged areas include Company, Domain, Registrar, Artificial Intelligence, and DNS.


  The Just Domain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Just Domain''s developer surface includes documentation, pricing, support, and 25 more developer resources.'
plans:
- name: Just Domain Plans Pricing
  plan_count: 6
  slug: justdomain-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Just Domain API Rules
  rule_count: 35
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 5
  slug: justdomain-ai-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 18.4
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 57.3
    developer_ergonomics: 20.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justdomain-ai/justdomain-ai-2026-12-08T222218.png
security:
- kind: domain-security
  name: Just Domain Domain Security
  slug: justdomain-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Just Domain Vulnerability Disclosure
  slug: justdomain-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: justdomain-ai
tags:
- Company
- Domain
- Registrar
- Artificial Intelligence
- DNS
- WHOIS
website: https://justdomain.ai/
---
