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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 3
  name: XSI-AI Agentic Access
  operation_count: 6
  slug: xsi-ai-com-agentic-access
  summary_line: 6 operations · 6 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.xsi-ai.com
  baseurl_source: declared
  description: The ats API from XSI-AI, for ats.
  name: XSI-AI Ats API
  slug: xsi-ai-com-ats-api
- baseURL: https://api.xsi-ai.com
  baseurl_source: declared
  description: The einvoice API from XSI-AI, for einvoice.
  name: XSI-AI Einvoice API
  slug: xsi-ai-com-einvoice-api
- baseURL: https://api.xsi-ai.com
  baseurl_source: declared
  description: The invoice API from XSI-AI, for invoice.
  name: XSI-AI Invoice API
  slug: xsi-ai-com-invoice-api
- baseURL: https://api.xsi-ai.com
  baseurl_source: declared
  description: The product-feed API from XSI-AI, for product-feed.
  name: XSI-AI Product Feed API
  slug: xsi-ai-com-product-feed-api
- baseURL: https://api.xsi-ai.com
  baseurl_source: declared
  description: The supplier-payment API from XSI-AI, for supplier-payment.
  name: XSI-AI Supplier Payment API
  slug: xsi-ai-com-supplier-payment-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/xsi-ai-com/agentic-access/xsi-ai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xsi-ai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xsi-ai-com/plans/xsi-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xsi-ai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xsi-ai-com/rules/xsi-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xsi-ai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xsi-ai-com/vocabulary/xsi-ai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xsi-ai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xsi-ai-com/conventions/xsi-ai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xsi-ai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/xsi-ai-com/conventions/xsi-ai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xsi-ai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xsi-ai-com/security/xsi-ai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xsi-ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xsi-ai-com/authentication/xsi-ai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xsi-ai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/xsi-ai-com/errors/xsi-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xsi-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xsi-ai-com/conformance/xsi-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xsi-ai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xsi-ai-com/llms/xsi-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xsi-ai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/xsi-ai-com/a2a/xsi-ai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xsi-ai-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xsi-ai-com/mcp/xsi-ai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xsi-ai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xsi-ai-com/well-known/xsi-ai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xsi-ai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/xsi-ai-com/well-known/xsi-ai-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xsi-ai-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/xsi-ai-com/well-known/xsi-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xsi-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xsi-ai-com/hosts/xsi-ai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xsi-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xsi-ai-com/vendors/xsi-ai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xsi-ai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xsi-ai.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://xsi-ai.com/catalogue/signup-page-audit-batch-20
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xsi-ai.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xsi-hq
- group: docs
  title: ''
  type: APIReference
  url: https://api.xsi-ai.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/xsi-ai-com/security/xsi-ai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xsi-ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xsi-ai-com/security/xsi-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xsi-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xsi-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.xsi-ai.com/openapi-featured.json
- group: commercial
  title: ''
  type: Pricing
  url: https://xsi-ai.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://xsi-ai.com/support
created: '2026-12-25'
description: XSI-AI provides x402 trust, fraud, compliance and verification APIs for AI agents, paid via USDC on Base. It offers a catalogue of 1,617 routes covering 862 distinct products and 755 preset configurations, including career site job search, invoice pre‑flight, product feed validation, supplier payment screening, e‑invoice diagnostics, company verification, URL safety checks, VAT verification, domain RDAP lookup and more. All services are billed per call, with transparent pricing and no subscription required.
image: https://xsi-ai.com/og-xsi-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.xsi-ai.com.
  name: XSI-AI MCP Server
  slug: xsi-ai-com-mcp-yml
modified: '2026-12-25'
name: XSI-AI
nav: Providers
network: true
overview: 'XSI-AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ats API, Einvoice API, Invoice API, and 2 more. Tagged areas include Company, Artificial Intelligence, Trust, Payments, and Compliance.


  The XSI-AI catalog on APIs.io includes 1 Spectral governance ruleset.


  XSI-AI''s developer surface includes authentication, signup flow, API reference, documentation, pricing, support, and 23 more developer resources.'
plans:
- name: XSI-AI Plans Pricing
  plan_count: 17
  slug: xsi-ai-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: XSI-AI API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: xsi-ai-com-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XSI-AI Authentication
  slug: xsi-ai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: XSI-AI Domain Security
  slug: xsi-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: XSI-AI Vulnerability Disclosure
  slug: xsi-ai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xsi-ai-com
tags:
- Company
- Artificial Intelligence
- Trust
- Payments
- Compliance
website: https://xsi-ai.com/
---
