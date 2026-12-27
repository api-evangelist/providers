---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/trycardinal-ai/lifecycle/trycardinal-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trycardinal-ai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/trycardinal-ai/hosts/trycardinal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trycardinal-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/trycardinal-ai/integrations/trycardinal-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trycardinal-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trycardinal-ai/vendors/trycardinal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trycardinal-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trycardinal.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.trycardinal.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trycardinal.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trycardinal.com/playbooks/pricing-page-twice
- group: auth
  href: https://artifacts.apis.io/trycardinal-ai/security/trycardinal-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trycardinal-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trycardinal-ai/security/trycardinal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycardinal-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trycardinal-ai/llms/trycardinal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycardinal-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/trycardinal-ai/lifecycle/trycardinal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trycardinal-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trycardinal.ai/
- group: commercial
  href: https://artifacts.apis.io/trycardinal-ai/plans/trycardinal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trycardinal-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.trycardinal.com/
- group: other
  title: ''
  type: Features
  url: https://www.trycardinal.com/product
- group: company
  title: ''
  type: Blog
  url: https://www.trycardinal.com/blog
- group: company
  title: ''
  type: About
  url: https://www.trycardinal.com/team
- group: start
  title: ''
  type: Login
  url: https://app.trycardinal.ai/login
- group: operate
  title: ''
  type: Contact
  url: https://calendly.com/trycardinal/gtm-chat
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/trycardinal-ai/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trycardinalai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/trycardinalai
coverage:
  checked: '2026-08-13'
  detail: 'Cardinal sells a half-software, half-service outbound sales product delivered through a customer application behind a Stytch login, not a developer product: contract discovery across four hosts on two domains found no OpenAPI, GraphQL SDL, AsyncAPI, MCP endpoint, agent card, webhook catalog, SDK, CLI or documentation site of any kind, there is no docs host to find (docs.trycardinal.ai and docs.trycardinal.com have no DNS record), the company''s own eleven-URL sitemap contains no docs, developers, pricing or legal path, and the one API hostname it still publishes (api.trycardinal.ai) is a dangling CNAME to a Render service that answers x-render-routing:no-server and presents no TLS certificate — the only public place the word "API" appears is as the name of the single component on its status page.'
  evidence:
  - status: 301
    url: https://trycardinal.ai/
  - status: 404
    url: https://www.trycardinal.com/openapi.json
  - status: 404
    url: https://www.trycardinal.com/llms.txt
  - status: 200
    url: https://www.trycardinal.com/sitemap.xml
  - status: 401
    url: https://app.trycardinal.ai/api
  - status: 404
    url: https://app.trycardinal.ai/openapi.json
  - status: 404
    url: https://app.trycardinal.ai/.well-known/agent-card.json
  - status: 409
    url: https://api.trycardinal.ai/
  - status: 404
    url: https://coordinator-api-wmxp.onrender.com/openapi.json
  - status: 200
    url: https://status.trycardinal.ai/api/v2/summary.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Cardinal is an AI platform for precision outbound sales — it markets itself as "revenue agents for high-growth companies" — built for go-to-market teams that want outbound to run as one engine instead of a stack of disconnected tools. Its agents build and refresh account lists from signals, monitor what prospects post and engage with, generate personalized snippets, and orchestrate end-to-end email and LinkedIn plays, while capturing inbound from website visitors, product signups and ad impressions. The company is a Y Combinator Winter 2026 company founded by Devishi Jha and Jianna Liu, based in San Francisco, and names Mintlify, Deepgram, Greptile, Giga and Luminai among its customers. Cardinal moved its primary web presence from trycardinal.ai to trycardinal.com during 2026: https://trycardinal.ai/ now HTTP 301s to https://www.trycardinal.com/ and the former deep pages on the .ai domain (/company, /product) return 404, though the company still runs its customer application,
  its email and its analytics identity on trycardinal.ai. The product is sold as half-software and half-service ("we wire into your existing stack and build agents around plays that already work for you"), delivered through a customer app at app.trycardinal.ai behind a Stytch login, with a Calendly GTM chat as the only publicly reachable entry point. It reads from and writes back to customer CRMs and says it adds a new integration every two weeks, but names none of them publicly and publishes no outbound API of its own: across four hosts on two domains this pass found no OpenAPI, GraphQL SDL, AsyncAPI, MCP server, agent card, webhook catalog, SDK, CLI, developer portal or documentation site. docs.trycardinal.ai does not resolve in DNS, api.trycardinal.ai is a dangling custom domain whose Render origin answers x-render-routing: no-server, and every /api/* path on the customer app returns HTTP 401 {"error":"Unauthorized"}.'
image: https://framerusercontent.com/assets/OZUI2MB2pSTkOci3gyWuOUWDoiQ.jpg
layout: provider
modified: '2026-08-13'
name: Cardinal
nav: Providers
network: true
overview: 'Cardinal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Outbound Sales, and Sales Automation.


  Cardinal''s developer surface includes pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Cardinal Plans Pricing
  plan_count: 0
  slug: trycardinal-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Cardinal Rate Limits
  slug: trycardinal-ai-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 19.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trycardinal-ai/trycardinal-ai-2026-09-02T164437.png
security:
- kind: domain-security
  name: Cardinal Domain Security
  slug: trycardinal-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Cardinal Trust Center
  slug: trycardinal-ai-trust-center
  summary_line: trust center published
slug: trycardinal-ai
tags:
- Company
- Artificial Intelligence
- Sales
- Outbound Sales
- Sales Automation
- Sales Engagement
- Go-To-Market
- Revenue Operations
- AI Agents
- Lead Generation
- Machine Learning
website: https://www.trycardinal.com/
---
