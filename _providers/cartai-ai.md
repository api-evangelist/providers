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
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: CartAI Agentic Access
  operation_count: 26
  slug: cartai-ai-agentic-access
  summary_line: 26 operations · 18 acting
api_count: 2
apis:
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: 'Checkout, catalog, payments and credentials endpoints: place an order from a product URL or product names, run programmatic or interactive checkout with status history, search products, get variant-le'
  name: CartAI API
  slug: cartai-api
- description: Open-source (Apache 2.0) local stdio MCP server, run with npx -y cartai-mcp-server and a CARTAI_API_KEY, exposing product search, payment sessions, credential sessions and async checkout as MCP tools;
  name: CartAI MCP Server
  slug: cartai-mcp-server
artifact_total: 12
asyncapis:
- description: ''
  name: Cartai Ai Webhooks
  slug: cartai-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cartai-ai/capabilities/cartai-ai-capability-edges.yml
  title: CartAI Business Capability Map
  type: CapabilityMap
  url: capabilities/cartai-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/cartai-ai/packages/cartai-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cartai-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cartai-ai/packages/cartai-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cartai-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/TheCartAI/cartai-mcp-server/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/cartai-ai/well-known/cartai-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cartai-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/cartai-ai/well-known/cartai-ai-cartai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cartai-ai-cartai-security.txt
- group: auth
  href: https://artifacts.apis.io/cartai-ai/security/cartai-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cartai-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/vocabulary/cartai-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cartai-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cartai-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/TheCartAI/cartai-mcp-server
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/cartai-mcp-server
- group: operate
  title: ''
  type: FAQ
  url: https://www.cartai.ai/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.cartai.ai/contact
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.cartai.ai/
- group: agent
  href: https://artifacts.apis.io/cartai-ai/agentic-access/cartai-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cartai-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/rules/cartai-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cartai-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/asyncapi/cartai-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cartai-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/cartai-ai/authentication/cartai-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cartai-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/errors/cartai-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cartai-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/conformance/cartai-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cartai-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cartai-ai/llms/cartai-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cartai-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cartai-ai/well-known/cartai-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartai-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartai-ai/hosts/cartai-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartai-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartai-ai/vendors/cartai-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartai-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cartai.ai/reference/getting-started-with-ease
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cartai.ai/reference/
- group: auth
  href: https://artifacts.apis.io/cartai-ai/security/cartai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cartai.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cartai.ai/reference/
- group: company
  title: ''
  type: Blog
  url: https://www.cartai.ai/blog
- group: company
  title: ''
  type: About
  url: https://www.cartai.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cartai.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cartai.ai/terms
- group: other
  title: ''
  type: APIsJSON
  url: https://www.cartai.ai/.well-known/apis.json
- group: docs
  title: Programmatic and interactive checkout
  type: Guide
  url: https://docs.cartai.ai/docs/programmatic-and-interactive-checkout
- group: agent
  title: Docs llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://docs.cartai.ai/llms.txt
- group: start
  title: ai.cartai/cartai-mcp-server
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=ai.cartai
- group: start
  title: ''
  type: SignUp
  url: https://portal.cartai.ai/
created: '2026-11-22'
description: 'CartAI is agentic checkout infrastructure for platforms: one API places orders on merchant sites worldwide, fully automatic (programmatic) or interactive, asking the customer only when a checkout needs it. Developers can search products, get variant-level price and stock, estimate totals with tax and shipping, and pay with a tokenized credential while the merchant stays the merchant of record. CartAI also ships an open-source MCP server (cartai-mcp-server on npm) and publishes a 95.88% checkout completion rate from its November 2026 benchmark. API keys are free with self-serve signup.'
image: https://framerusercontent.com/assets/rj32zIyR11EQviOlmHnIYume3aU.png
layout: provider
mcp_servers:
- description: ''
  name: CartAI MCP Server
  slug: cartai-mcp-server
- description: MCP server requiring an API key; 13 tools listed.
  name: CartAI MCP Server
  slug: cartai-mcp-server-2
modified: '2026-12-03'
name: CartAI
nav: Providers
network: true
overview: 'CartAI publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Payments, Automation, E-Commerce, and Checkout.


  The CartAI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CartAI''s developer surface includes FAQ, authentication, getting-started guide, API reference, documentation, engineering blog, signup flow, and 31 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: CartAI API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 5
  slug: cartai-ai-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.8
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 46.6
    developer_ergonomics: 45.9
    discoverability: 88.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CartAI Authentication
  slug: cartai-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CartAI Domain Security
  slug: cartai-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CartAI Vulnerability Disclosure
  slug: cartai-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: cartai-ai-checkout-process
  slug: cartai-ai-checkout-process
  url: https://artifacts.apis.io/cartai-ai/skills/cartai-ai-checkout-process.md
- name: cartai-ai-payment-flow
  slug: cartai-ai-payment-flow
  url: https://artifacts.apis.io/cartai-ai/skills/cartai-ai-payment-flow.md
slug: cartai-ai
tags:
- Artificial Intelligence
- Payments
- Automation
- E-Commerce
- Checkout
- Agentic Commerce
- MCP
website: https://www.cartai.ai/
---
