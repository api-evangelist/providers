---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ConnectMeGuru Agentic Access
  operation_count: 7
  slug: connectmeguru-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 2
apis:
- description: 'Wholesale eSIM partner API documented on the partner portal: wallet and balance, crypto deposits, catalog and plans, eSIM ordering, order query and QR codes, usage telemetry, top-ups, cancellation and'
  name: ConnectMeGuru B2B Wholesale API
  slug: connectmeguru-b2b-wholesale-api
- baseURL: https://www.connectmeguru.com
  baseurl_source: declared
  description: The Agentic API from ConnectMeGuru — 4 operation(s) for agentic.
  name: ConnectMeGuru Agentic API
  slug: connectmeguru-com-agentic-api
- baseURL: https://www.connectmeguru.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Discount API from ConnectMeGuru — 2 operation(s) for discount.
  name: ConnectMeGuru Discount API
  slug: connectmeguru-com-discount-api
- baseURL: https://www.connectmeguru.com
  baseurl_source: declared
  description: The Products API from ConnectMeGuru — 1 operation(s) for products.
  name: ConnectMeGuru Products API
  slug: connectmeguru-com-products-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/connectmeguru-com/capabilities/connectmeguru-com-capability-edges.yml
  title: ConnectMeGuru Business Capability Map
  type: CapabilityMap
  url: capabilities/connectmeguru-com-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://www.connectmeguru.com/api/mcp
- group: agent
  href: https://artifacts.apis.io/connectmeguru-com/agentic-access/connectmeguru-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connectmeguru-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/connectmeguru-com/rate-limits/connectmeguru-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/connectmeguru-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/rules/connectmeguru-com-rules.yml
  title: ''
  type: Spectral
  url: rules/connectmeguru-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/connectmeguru-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/conventions/connectmeguru-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/connectmeguru-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/conventions/connectmeguru-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connectmeguru-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/lifecycle/connectmeguru-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connectmeguru-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/errors/connectmeguru-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/connectmeguru-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/errors/connectmeguru-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/connectmeguru-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/connectmeguru-com/conformance/connectmeguru-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connectmeguru-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/connectmeguru-com/overlays/connectmeguru-com-agentic-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/connectmeguru-com-agentic-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/connectmeguru-com/llms/connectmeguru-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectmeguru-com-llms.txt
- group: other
  href: https://artifacts.apis.io/connectmeguru-com/a2a/connectmeguru-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/connectmeguru-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/connectmeguru-com/mcp/connectmeguru-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/connectmeguru-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/connectmeguru-com/well-known/connectmeguru-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connectmeguru-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/connectmeguru-com/hosts/connectmeguru-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectmeguru-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/connectmeguru-com/integrations/connectmeguru-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/connectmeguru-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/connectmeguru-com/packages/connectmeguru-com-packages.yml
  title: ''
  type: SDKs
  url: packages/connectmeguru-com-packages.yml
- group: build
  href: https://artifacts.apis.io/connectmeguru-com/packages/connectmeguru-com-packages.yml
  title: ''
  type: Packages
  url: packages/connectmeguru-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/connectmeguru-com/authentication/connectmeguru-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connectmeguru-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/connectmeguru-com/security/connectmeguru-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectmeguru-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connectmeguru.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.connectmeguru.com/developers/agentic
- group: docs
  title: ''
  type: Documentation
  url: https://partner.connectmeguru.com/docs
- group: start
  title: ''
  type: Portal
  url: https://partner.connectmeguru.com/
- group: operate
  title: ''
  type: Support
  url: https://www.connectmeguru.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.connectmeguru.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://www.connectmeguru.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConnectMeGuru
- group: commercial
  title: ''
  type: Pricing
  url: https://www.connectmeguru.com/tools/plans-catalog
- group: start
  title: ''
  type: SignUp
  url: https://www.connectmeguru.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://www.connectmeguru.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectmeguru.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectmeguru.com/pages/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.connectmeguru.com/pages/cancellation-refund-policy
- group: company
  title: ''
  type: About
  url: https://www.connectmeguru.com/pages/about
- group: commercial
  href: https://artifacts.apis.io/connectmeguru-com/terms/connectmeguru-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connectmeguru-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connectmeguru-com/privacy/connectmeguru-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connectmeguru-com-privacy-policy.yml
created: '2026-11-04'
description: ConnectMeGuru (connectmeguru.com) is an online travel eSIM reseller that sells instant prepaid 4G/5G data plans for 190+ countries and multi-country regions, delivered as a QR code with a customer wallet, Stripe/PayPal payments and 24/7 support. Beyond its consumer storefront it runs a B2B partner portal (partner.connectmeguru.com) offering wholesale eSIM pricing, white-label storefronts and a REST wholesale API authenticated with API key and secret headers, plus an Agentic API for AI agents with HTTP 402 USDT settlement and a public Model Context Protocol (MCP) server at /api/mcp for Claude, Cursor and other agent clients.
image: https://www.connectmeguru.com/og-image.jpg
layout: provider
mcp_servers:
- description: ''
  name: ConnectMeGuru MCP Server
  slug: mcp
modified: '2026-11-04'
name: ConnectMeGuru
nav: Providers
network: true
overview: 'ConnectMeGuru publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agentic API, Discount API, Products API, and 1 more. Tagged areas include Company, eSIM, Travel, Telecommunications, and Mobile Data.


  The ConnectMeGuru catalog on APIs.io includes 1 Spectral governance ruleset.


  ConnectMeGuru''s developer surface includes authentication, documentation, developer portal, support, FAQ, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: ConnectMeGuru Plans Pricing
  plan_count: 0
  slug: connectmeguru-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: ConnectMeGuru Rate Limits
  slug: connectmeguru-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ConnectMeGuru API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: connectmeguru-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ConnectMeGuru Authentication
  slug: connectmeguru-com-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: ConnectMeGuru Domain Security
  slug: connectmeguru-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: agentic-esim-purchase
  slug: connectmeguru-com-agentic-esim-purchase
  url: https://artifacts.apis.io/connectmeguru-com/skills/connectmeguru-com-agentic-esim-purchase.md
- name: esim-catalog-and-coupons
  slug: connectmeguru-com-esim-catalog-and-coupons
  url: https://artifacts.apis.io/connectmeguru-com/skills/connectmeguru-com-esim-catalog-and-coupons.md
slug: connectmeguru-com
tags:
- Company
- eSIM
- Travel
- Telecommunications
- Mobile Data
- Connectivity
- Wholesale
- MCP
- AI Agents
website: https://www.connectmeguru.com/
---
