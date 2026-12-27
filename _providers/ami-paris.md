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
  score: 22.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-facing commerce surface for the AMI Paris Shopify storefront — a Universal Commerce Protocol (UCP) MCP endpoint for catalog search, cart, checkout, fulfillment, discount, and order operations, p
  name: AMI Paris Agent Commerce (UCP)
  slug: ami-paris-agent-commerce-ucp
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/ami-paris/hosts/ami-paris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ami-paris-hosts.yml
- group: other
  href: https://artifacts.apis.io/ami-paris/vendors/ami-paris-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ami-paris-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amiparis.com/pages/terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://www.amiparis.com/collections/unisex-new-arrivals
- group: company
  title: ''
  type: BlogRSS
  url: https://www.amiparis.com/collections/unisex-new-arrivals.atom
- group: company
  title: ''
  type: Website
  url: https://amiparis.com
- group: start
  title: ''
  type: Login
  url: https://www.amiparis.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://www.amiparis.com/pages/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amiparis.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ami-paris/mcp/ami-paris-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ami-paris-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ami-paris/llms/ami-paris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ami-paris-llms.txt
- group: agent
  href: https://artifacts.apis.io/ami-paris/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ami-paris/well-known/ami-paris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ami-paris-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ami-paris/authentication/ami-paris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ami-paris-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ami-paris/scopes/ami-paris-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ami-paris-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ami-paris/security/ami-paris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ami-paris-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ami-paris/privacy/ami-paris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ami-paris-privacy-policy.yml
coverage:
  checked: '2026-12-08'
  detail: Front page renders only a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://amiparis.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'AMI Paris is a French contemporary ready-to-wear fashion house founded in 2011 by Alexandre Mattiussi and headquartered in Paris, known for its "Ami de coeur" heart logo. It sells menswear, womenswear, and accessories direct-to-consumer through amiparis.com, an online store built on Shopify. The store exposes a real agent-commerce surface: a Universal Commerce Protocol (UCP, ucp.dev) MCP endpoint advertised in /.well-known/ucp, a published /llms.txt and /agents.md with agent instructions, Shopify Customer Account OIDC/OAuth2 authentication, and read-only product/collection JSON endpoints. It was surfaced as a portfolio company of HongShan (Sequoia China) and profiled by the API Evangelist enrichment pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ami-paris.png
layout: provider
mcp_servers:
- description: Remote MCP server at amiparis-prod.myshopify.com over HTTP; 5 tools listed.
  name: AMI Paris MCP Server
  slug: ami-paris-ucp
modified: '2026-10-06'
name: AMI Paris
nav: Providers
network: true
overview: 'AMI Paris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Retail, and E-Commerce.


  AMI Paris'' developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 19
scopes:
- name: AMI Paris Scopes
  scope_count: 4
  slug: ami-paris-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 18.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.6
  provenance:
    mcp: platform-generated
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ami-paris/ami-paris-2026-08-07T161333.png
security:
- kind: authentication
  name: AMI Paris Authentication
  slug: ami-paris-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: AMI Paris Domain Security
  slug: ami-paris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ami-paris-agents
  slug: ami-paris-agents
  url: https://artifacts.apis.io/ami-paris/skills/ami-paris-agents.md
slug: ami-paris
tags:
- Company
- Consumer
- Fashion
- Retail
- E-Commerce
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
website: https://amiparis.com
---
