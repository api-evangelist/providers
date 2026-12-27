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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Shopify Storefront GraphQL API for the Slingshot Bio online store, declared by the company in its own /.well-known/api-catalog. Serves products, collections, cart and checkout operations for the c
  name: Slingshot Bio Storefront GraphQL API
  slug: slingshot-bio-storefront-graphql-api
- description: The Sanity Content Lake GROQ query API for the Slingshot Bio editorial surface — pages, resources, blog posts, press releases, product sheets and webinars — declared by the company in its own /.well-k
  name: Slingshot Bio Content Lake GROQ API
  slug: slingshot-bio-content-lake-groq-api
- description: 'A live Model Context Protocol server for the Slingshot Bio store, answering anonymous tools/list over HTTP JSON-RPC with five tools: search_catalog, get_product_details, get_cart, update_cart and sear'
  name: Slingshot Bio Storefront MCP Server
  slug: slingshot-bio-storefront-mcp-server
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.slingshotbio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.slingshotbio.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.slingshotbio.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.slingshotbio.com/collections/catalog-products
- group: start
  title: ''
  type: SignUp
  url: https://www.slingshotbio.com/request-a-quote-for-cell-mimics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slingshotbio.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slingshotbio.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/slingshot-biosciences/well-known/slingshot-biosciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slingshot-biosciences-well-known.yml
- group: other
  href: https://artifacts.apis.io/slingshot-biosciences/well-known/slingshot-biosciences-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/slingshot-biosciences-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/slingshot-biosciences/llms/slingshot-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slingshot-biosciences-llms.txt
- group: auth
  href: https://artifacts.apis.io/slingshot-biosciences/authentication/slingshot-biosciences-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slingshot-biosciences-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slingshot-biosciences/scopes/slingshot-biosciences-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/slingshot-biosciences-scopes.yml
- group: design
  href: https://artifacts.apis.io/slingshot-biosciences/conventions/slingshot-biosciences-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slingshot-biosciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/slingshot-biosciences/data-model/slingshot-biosciences-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slingshot-biosciences-data-model.yml
- group: design
  href: https://artifacts.apis.io/slingshot-biosciences/lifecycle/slingshot-biosciences-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slingshot-biosciences-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slingshot-biosciences/conformance/slingshot-biosciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slingshot-biosciences-conformance.yml
- group: design
  href: https://artifacts.apis.io/slingshot-biosciences/errors/slingshot-biosciences-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slingshot-biosciences-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/slingshot-biosciences/security/slingshot-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slingshot-biosciences-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/slingshot-biosciences/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-05'
description: 'Slingshot Biosciences is an Emeryville, California biotechnology company that engineers synthetic cell mimics — hydrogel-based particles that behave like real cells — as reproducible reference materials and controls for flow cytometry, spectral unmixing, immunophenotyping, cell and gene therapy potency assays, and instrument standardization. Its product families include TruCytes biomarker controls, ViaComp cell health controls, FlowCytes and ScatterBridge calibration controls, SpectraComp compensation and unmixing controls, QuantCytes quantitation controls and StimCytes functional controls. The company sells direct through a Shopify-backed storefront and publishes an unusually complete agent-facing surface for a life-sciences vendor: an llms.txt, an RFC 9727 /.well-known/api-catalog naming its Shopify Storefront GraphQL and Sanity Content Lake GROQ endpoints, content negotiation that serves markdown twins of every canonical page to agents that send Accept: text/markdown, and
  a live Shopify Storefront MCP server.'
image: https://www.slingshotbio.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at slingshot-bio.myshopify.com over HTTP; 5 tools listed.
  name: Slingshot Biosciences MCP Server
  slug: slingshot-bio-storefront
modified: '2026-08-05'
name: Slingshot Biosciences
nav: Providers
network: true
overview: 'Slingshot Biosciences is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Flow Cytometry, and Laboratory.


  Slingshot Biosciences'' developer surface includes engineering blog, support, pricing, signup flow, authentication, and 14 more developer resources.'
random_paper: 31
scopes:
- name: Slingshot Biosciences Scopes
  scope_count: 4
  slug: slingshot-biosciences-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 12.1
      score: 25.2
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 28.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slingshot-biosciences/slingshot-biosciences-2026-09-02T155853.png
security:
- kind: authentication
  name: Slingshot Biosciences Authentication
  slug: slingshot-biosciences-authentication
  summary_line: none/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Slingshot Biosciences Domain Security
  slug: slingshot-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Build a Slingshot Bio cart and hand off to checkout
  slug: slingshot-biosciences-build-and-checkout-cart
  url: https://artifacts.apis.io/slingshot-biosciences/skills/slingshot-biosciences-build-and-checkout-cart.md
- name: Find Slingshot Bio cell mimic controls
  slug: slingshot-biosciences-find-cell-mimic-controls
  url: https://artifacts.apis.io/slingshot-biosciences/skills/slingshot-biosciences-find-cell-mimic-controls.md
- name: Read slingshotbio.com as markdown
  slug: slingshot-biosciences-read-site-as-markdown
  url: https://artifacts.apis.io/slingshot-biosciences/skills/slingshot-biosciences-read-site-as-markdown.md
slug: slingshot-biosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Flow Cytometry
- Laboratory
- Synthetic Biology
- Diagnostics
- Cell Therapy
- E-Commerce
- GraphQL
- MCP
website: https://www.slingshotbio.com/
---
