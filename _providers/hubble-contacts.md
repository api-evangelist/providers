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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Agent-facing commerce surface for the Hubble Contacts online store, implementing the Universal Commerce Protocol (UCP) over MCP/JSON-RPC. Hubble''s own /agents.md documents the flow: discover capabilit'
  name: Hubble Contacts UCP Commerce (MCP)
  slug: hubble-contacts-ucp-commerce
- description: 'Unauthenticated read-only JSON over the Hubble Contacts storefront catalog, documented in Hubble''s own /agents.md for agents that only need to read store data without transacting: /products.json for t'
  name: Hubble Contacts Storefront Product JSON
  slug: hubble-contacts-storefront-json
- description: 'The Shopify Storefront GraphQL API as served on Hubble Contacts'' own host at /api/{version}/graphql.json. It answers unauthenticated: full introspection and real data queries both return 200 with no s'
  name: Hubble Contacts Storefront GraphQL API
  slug: hubble-contacts-storefront-graphql
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/hubble-contacts/security/hubble-contacts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubble-contacts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hubblecontacts.com/
- group: start
  title: ''
  type: SignUp
  url: https://account.hubblecontacts.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hubblecontacts.com/contact-lenses/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tos.hubblecontacts.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.hubblecontacts.com/
- group: operate
  title: ''
  type: Support
  url: https://www.hubblecontacts.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.hubblecontacts.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.hubblecontacts.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hubblecontacts
- group: other
  title: ''
  type: Accessibility
  url: https://www.hubblecontacts.com/accessibility-statement/
- group: docs
  title: ''
  type: Documentation
  url: https://account.hubblecontacts.com/agents.md
- group: agent
  href: https://artifacts.apis.io/hubble-contacts/llms/hubble-contacts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubble-contacts-llms.txt
- group: agent
  href: https://artifacts.apis.io/hubble-contacts/well-known/hubble-contacts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubble-contacts-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hubble-contacts/mcp/hubble-contacts-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hubble-contacts-mcp.yml
- group: build
  href: https://artifacts.apis.io/hubble-contacts/mcp/hubble-contacts-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hubble-contacts-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/hubble-contacts/authentication/hubble-contacts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubble-contacts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hubble-contacts/scopes/hubble-contacts-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hubble-contacts-scopes.yml
- group: design
  href: https://artifacts.apis.io/hubble-contacts/conformance/hubble-contacts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubble-contacts-conformance.yml
- group: design
  href: https://artifacts.apis.io/hubble-contacts/errors/hubble-contacts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubble-contacts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hubble-contacts/lifecycle/hubble-contacts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubble-contacts-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hubble-contacts/conventions/hubble-contacts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubble-contacts-conventions.yml
- group: design
  href: https://artifacts.apis.io/hubble-contacts/data-model/hubble-contacts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hubble-contacts-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hubble-contacts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/hubble-contacts/graphql/hubble-contacts-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/hubble-contacts-storefront.graphql
- group: build
  href: https://artifacts.apis.io/hubble-contacts/collections/hubble-contacts-doctor-ecp.postman_collection.json
  title: ''
  type: Postman
  url: collections/hubble-contacts-doctor-ecp.postman_collection.json
- group: build
  href: https://artifacts.apis.io/hubble-contacts/collections/hubble-contacts-collections.yml
  title: ''
  type: PostmanCollection
  url: collections/hubble-contacts-collections.yml
- group: commercial
  href: https://artifacts.apis.io/hubble-contacts/terms/hubble-contacts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hubble-contacts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hubble-contacts/privacy/hubble-contacts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubble-contacts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hubble-contacts/eligibility/hubble-contacts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hubble-contacts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hubble-contacts/ai-preferences/hubble-contacts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hubble-contacts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hubble-contacts/data-license/hubble-contacts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hubble-contacts-data-license.yml
created: '2026-08-04'
description: 'Hubble Contacts is a New York-based direct-to-consumer vision care brand that sells prescription contact lenses, eyeglasses, sunglasses and eye care accessories on a personalized subscription model, shipping daily, weekly and monthly lenses — its own Classic, Hydro and SkyHy lines alongside third-party brands such as Acuvue, Bausch + Lomb, Biotrue and DAILIES — direct to customers at prices it advertises as up to 30% below comparable retail. Its public machine-readable surface is not a developer API but an agent-commerce one: the storefront at account.hubblecontacts.com publishes /llms.txt and /agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an MCP endpoint at /api/ucp/mcp for agent-driven catalog search, cart, checkout and order flows, OAuth 2.0 / OpenID Connect customer account discovery documents, and unauthenticated read-only product and collection JSON endpoints. Undocumented but wide open beside them sits the full Shopify Storefront
  GraphQL API on the same host — 416 types, anonymous, introspectable, and the only place the company''s subscription selling plans are modelled.'
image: https://hubblecontacts.com/static/Hubble-Contacts-Homepage-Inset-Image-mobile.webp
layout: provider
mcp_servers:
- description: Remote MCP server at account.hubblecontacts.com over HTTP; 13 tools listed.
  name: Hubble Contacts MCP Server
  slug: hubble-contacts-ucp
modified: '2026-08-04'
name: Hubble Contacts
nav: Providers
network: true
overview: 'Hubble Contacts is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Health, and Vision Care.


  Hubble Contacts'' developer surface includes signup flow, pricing, support, engineering blog, documentation, authentication, and 26 more developer resources.'
random_paper: 14
scopes:
- name: Hubble Contacts Scopes
  scope_count: 4
  slug: hubble-contacts-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 28.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 34.3
    discoverability: 80.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hubble-contacts/hubble-contacts-2026-08-07T170351.png
security:
- kind: authentication
  name: Hubble Contacts Authentication
  slug: hubble-contacts-authentication
  summary_line: oauth2/openIdConnect/http/none · 2 schemes
- kind: domain-security
  name: Hubble Contacts Domain Security
  slug: hubble-contacts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Buy from Hubble Contacts as an agent over UCP/MCP
  slug: hubble-contacts-agent-checkout
  url: https://artifacts.apis.io/hubble-contacts/skills/hubble-contacts-agent-checkout.md
- name: Browse the Hubble Contacts catalog without authenticating
  slug: hubble-contacts-browse-catalog
  url: https://artifacts.apis.io/hubble-contacts/skills/hubble-contacts-browse-catalog.md
- name: Query the Hubble Contacts storefront over GraphQL
  slug: hubble-contacts-graphql-storefront
  url: https://artifacts.apis.io/hubble-contacts/skills/hubble-contacts-graphql-storefront.md
slug: hubble-contacts
tags:
- Company
- E-Commerce
- Retail
- Health
- Vision Care
- Contact Lenses
- Subscription
- Agentic Commerce
- MCP
- Shopify
- GraphQL
website: https://www.hubblecontacts.com/
---
