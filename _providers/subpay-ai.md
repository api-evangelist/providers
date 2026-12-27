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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Document Reading API for Developers – reads construction pay applications and change orders from PDF to JSON.
  name: Subpay Document Reading API
  slug: subpay-document-reading-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/subpay-ai/conformance/subpay-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subpay-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subpay-ai/llms/subpay-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subpay-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/subpay-ai/mcp/subpay-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/subpay-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/subpay-ai/hosts/subpay-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subpay-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/subpay-ai/vendors/subpay-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/subpay-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subpay.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subpay.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://subpay.ai/login
- group: docs
  title: ''
  type: APIReference
  url: https://subpay.ai/developers
- group: auth
  href: https://artifacts.apis.io/subpay-ai/security/subpay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subpay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subpay.ai/
- group: commercial
  href: https://artifacts.apis.io/subpay-ai/terms/subpay-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/subpay-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/subpay-ai/privacy/subpay-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/subpay-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/subpay-ai/data-license/subpay-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/subpay-ai-data-license.yml
created: '2026-10-29'
description: Subpay AI is a fintech company focused on providing AI-driven payment solutions for businesses and consumers. Leveraging advanced machine learning algorithms, Subpay AI streamlines transaction processing, fraud detection, and financial analytics. The platform offers APIs for payment initiation, settlement, and reporting, enabling seamless integration with e‑commerce, SaaS, and mobile applications. Subpay AI emphasizes security, compliance, and scalability, aiming to reduce operational costs and improve user experience across the payment ecosystem.
image: https://subpay.ai/opengraph-image.png?opengraph-image.026dwc32f98zk.png
layout: provider
mcp_servers:
- description: Remote MCP server at subpay.ai.
  name: subpay-ai MCP Server
  slug: subpay-ai-mcp-yml
modified: '2026-10-29'
name: subpay-ai
nav: Providers
network: true
overview: 'subpay-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Artificial Intelligence, and Machine Learning.


  subpay-ai''s developer surface includes API reference and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/subpay-ai/subpay-ai-2026-11-03T143951.png
security:
- kind: domain-security
  name: subpay-ai Domain Security
  slug: subpay-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: subpay-ai
tags:
- Fintech
- Payments
- Artificial Intelligence
- Machine Learning
website: https://subpay.ai/
---
