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
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-driven commerce over the official 52TOYS Shopify storefront via the Universal Commerce Protocol MCP endpoint — catalog search, cart, and buyer-approved checkout. Read-only catalog browsing is un
  name: 52TOYS Agentic Commerce (UCP)
  slug: 52toys-agentic-commerce-ucp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/52toys/mcp/52toys-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/52toys-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/52toys/hosts/52toys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/52toys-hosts.yml
- group: other
  href: https://artifacts.apis.io/52toys/vendors/52toys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/52toys-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://hi52toys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hi52toys.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/52toys/llms/52toys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/52toys-llms.txt
- group: agent
  href: https://artifacts.apis.io/52toys/mcp/52toys-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/52toys-mcp.yml
- group: agent
  href: https://artifacts.apis.io/52toys/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/52toys/authentication/52toys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/52toys-authentication.yml
- group: auth
  href: https://artifacts.apis.io/52toys/scopes/52toys-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/52toys-scopes.yml
- group: design
  href: https://artifacts.apis.io/52toys/conventions/52toys-conventions.yml
  title: ''
  type: Conventions
  url: conventions/52toys-conventions.yml
- group: agent
  href: https://artifacts.apis.io/52toys/well-known/52toys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/52toys-well-known.yml
- group: auth
  href: https://artifacts.apis.io/52toys/security/52toys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/52toys-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://hi52toys.com/account/register
- group: start
  title: ''
  type: Login
  url: https://hi52toys.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://hi52toys.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hi52toys.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hi52toys.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/52toys/terms/52toys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/52toys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/52toys/privacy/52toys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/52toys-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/52toys/eligibility/52toys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/52toys-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/52toys/ai-preferences/52toys-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/52toys-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/52toys/data-license/52toys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/52toys-data-license.yml
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found despite accessible markdown documentation.
  evidence:
  - status: 200
    url: https://hi52toys.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: '52TOYS is a leading IP-driven toy and collectibles company founded in Beijing in 2015 on the brand proposition "Play for Fun." It designs and produces blind boxes, articulated figures, mechanical and model kits, plush, keychains, and lifestyle merchandise across 100+ owned and licensed IPs — original hits like BEASTBOX, Panda Roll, Nook, and POUKAPOUKA alongside global licenses such as Crayon Shin-chan, Minions, and Tom and Jerry. Its official global storefront runs on Shopify at hi52toys.com (52toys.com redirects there) and is notably agent-native: it publishes an llms.txt, a Universal Commerce Protocol (UCP) merchant profile, a hosted UCP MCP endpoint for agent-driven commerce, and Shopify customer-account OpenID Connect discovery. Surfaced in the API Evangelist network as a Qiming portfolio company.'
image: https://hi52toys.com/cdn/shop/files/52Toys_Logo.png?v=1763377030&width=2048
layout: provider
mcp_servers:
- description: Remote MCP server at hi52toys.com over HTTP; 6 tools listed.
  name: 52TOYS MCP Server
  slug: 52toys-ucp-shopping
modified: '2026-07-17'
name: 52TOYS
nav: Providers
network: true
overview: '52TOYS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Collectibles, Toys, and Retail.


  52TOYS''s developer surface includes authentication, signup flow, support, and 20 more developer resources.'
random_paper: 6
scopes:
- name: 52TOYS Scopes
  scope_count: 4
  slug: 52toys-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 21.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.9
  provenance:
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/52toys/52toys-2026-07-25T181212.png
security:
- kind: authentication
  name: 52TOYS Authentication
  slug: 52toys-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: 52TOYS Domain Security
  slug: 52toys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shop-the-52toys-store-as-an-agent-ucp
  slug: 52toys-agentic-shopping
  url: https://artifacts.apis.io/52toys/skills/52toys-agentic-shopping.md
slug: 52toys
tags:
- Company
- Consumer
- Collectibles
- Toys
- Retail
- E-Commerce
- Shopify
- Agentic Commerce
website: https://hi52toys.com
---
