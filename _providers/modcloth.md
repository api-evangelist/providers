---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Universal Commerce Protocol shopping service exposed over MCP — search the catalog, build a cart, and run a buyer-approved checkout.
  name: Modcloth UCP Agentic Commerce (MCP)
  slug: modcloth-ucp-agentic-commerce-mcp
- description: Read-only Shopify Storefront JSON for products, collections, and search — no authentication required.
  name: Modcloth Storefront JSON (read-only)
  slug: modcloth-storefront-json-read-only
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://modcloth.com
- group: docs
  title: ''
  type: Documentation
  url: https://modcloth.com/agents.md
- group: agent
  href: https://artifacts.apis.io/modcloth/mcp/modcloth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modcloth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modcloth/skills/modcloth-agentic-shopping.md
  title: ''
  type: AgentSkill
  url: skills/modcloth-agentic-shopping.md
- group: agent
  href: https://artifacts.apis.io/modcloth/llms/modcloth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modcloth-llms.txt
- group: agent
  href: https://artifacts.apis.io/modcloth/well-known/modcloth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modcloth-well-known.yml
- group: auth
  href: https://artifacts.apis.io/modcloth/authentication/modcloth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modcloth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modcloth/scopes/modcloth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/modcloth-scopes.yml
- group: design
  href: https://artifacts.apis.io/modcloth/conventions/modcloth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modcloth-conventions.yml
- group: design
  href: https://artifacts.apis.io/modcloth/conformance/modcloth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modcloth-conformance.yml
- group: design
  href: https://artifacts.apis.io/modcloth/lifecycle/modcloth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modcloth-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/modcloth/security/modcloth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modcloth-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://account.modcloth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modcloth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modcloth.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/modcloth/terms/modcloth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modcloth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modcloth/privacy/modcloth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modcloth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modcloth/eligibility/modcloth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modcloth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/modcloth/data-license/modcloth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modcloth-data-license.yml
created: '2026-07-17'
description: 'Modcloth is a vintage-inspired, indie and retro women''s fashion retailer selling dresses, apparel, footwear, and accessories through its Shopify-hosted online store at modcloth.com. Surfaced as a portfolio company of Norwest Venture Partners, the store exposes a real agent-facing commerce surface: a Universal Commerce Protocol (UCP) shopping service over an MCP endpoint, Shopify customer-account OAuth 2.0 / OpenID Connect, published /llms.txt and /agents.md agent instructions, and read-only Shopify Storefront JSON for catalog and collections. Checkout requires contemporaneous buyer approval.'
image: https://modcloth.com/cdn/shop/files/ModCloth_Logo_1200x628_15dc462f-196f-49fb-a86d-79841942351e.jpg?v=1750463087
layout: provider
mcp_servers:
- description: Remote MCP server at modcloth.com over HTTP; 6 tools listed.
  name: Modcloth MCP Server
  slug: modcloth-ucp-shopping
modified: '2026-07-20'
name: Modcloth
nav: Providers
network: true
overview: 'Modcloth is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Fashion, and Apparel.


  Modcloth''s developer surface includes documentation, authentication, and 17 more developer resources.'
random_paper: 18
scopes:
- name: Modcloth Scopes
  scope_count: 4
  slug: modcloth-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modcloth/modcloth-2026-08-07T183919.png
security:
- kind: authentication
  name: Modcloth Authentication
  slug: modcloth-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Modcloth Domain Security
  slug: modcloth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Shop Modcloth as an agent (UCP)
  slug: modcloth-agentic-shopping
  url: https://artifacts.apis.io/modcloth/skills/modcloth-agentic-shopping.md
slug: modcloth
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Apparel
- Shopify
- Agentic Commerce
- MCP
website: https://modcloth.com
---
