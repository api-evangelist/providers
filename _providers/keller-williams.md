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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Keller Williams Agentic Access
  operation_count: 7
  slug: keller-williams-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: Keller Williams uses OpenID Connect on top of OAuth 2.0 to grant a partner application access to an individual KW user's Command data. The authorization server at partners.api.kw.com/idp serves a publ
  name: KW Partner Identity API (OpenID Connect)
  slug: keller-williams-partner-identity-api
- description: 'The partner-facing surface behind the KW Marketplace, where vendors sell products to Keller Williams agents. Keller Williams pushes subscription lifecycle events — subscription creation, subscription '
  name: KW Marketplace Subscription & Metered Billing API
  slug: keller-williams-marketplace-subscription-api
- baseURL: https://partners.api.kw.com/v2
  baseurl_source: declared
  description: The Search API from Keller Williams — 5 operation(s) for search.
  name: Keller Williams Search API
  phrasing_intents:
  - id: listings-read
    intent: Search broker-owned listings
    question: Which broker-owned listings does a broker have?
  - id: listings-create
    intent: Create a listing
    question: How do I add a new listing to the KW Listings Service?
  - id: listings-details-delete
    intent: Delete a listing
    question: How do I remove a listing from the KW Listings Service?
  - id: listings-details-update
    intent: Update a listing
    question: How do I change the price or status of an existing listing?
  - id: listings-read-by-table
    intent: Get the listings lookup table
    question: What does the listings lookup table contain?
  - id: listings-region-details-read
    intent: Get a region's listing details
    question: How do I see the listing details for a region?
  - id: listings-region-people-read
    intent: List people in an organization
    question: Who are the people in a given organization?
  phrasing_ops: 7
  slug: keller-williams-search-api
arazzos:
- description: Resolve the KW controlled vocabularies, create a KWLS listing, then read it back to confirm it indexed.
  name: Publish a KW Worldwide listing
  slug: keller-williams-publish-listing
artifact_total: 16
asyncapis:
- description: ''
  name: Keller Williams Marketplace Webhooks
  slug: keller-williams-marketplace-webhooks
collections:
- collection_type: open
  name: KW Listings Search
  slug: open-keller-williams-listings-search
common:
- group: other
  href: https://artifacts.apis.io/keller-williams/capabilities/keller-williams-capability-edges.yml
  title: Keller Williams Business Capability Map
  type: CapabilityMap
  url: capabilities/keller-williams-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/keller-williams/overlays/keller-williams-listings-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keller-williams-listings-search-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/keller-williams/mcp/keller-williams-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/keller-williams-mcp.yml
- group: agent
  href: https://artifacts.apis.io/keller-williams/agentic-access/keller-williams-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keller-williams-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keller-williams/security/keller-williams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keller-williams-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keller-williams/authentication/keller-williams-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keller-williams-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keller-williams/scopes/keller-williams-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/keller-williams-scopes.yml
- group: design
  href: https://artifacts.apis.io/keller-williams/conventions/keller-williams-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keller-williams-conventions.yml
- group: design
  href: https://artifacts.apis.io/keller-williams/errors/keller-williams-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/keller-williams-error-codes.yml
- group: design
  href: https://artifacts.apis.io/keller-williams/lifecycle/keller-williams-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keller-williams-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kw.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.kw.com/base-path-migration-guide
- group: design
  href: https://artifacts.apis.io/keller-williams/conformance/keller-williams-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keller-williams-conformance.yml
- group: design
  href: https://artifacts.apis.io/keller-williams/data-model/keller-williams-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keller-williams-data-model.yml
- group: build
  href: https://artifacts.apis.io/keller-williams/packages/keller-williams-packages.yml
  title: ''
  type: Packages
  url: packages/keller-williams-packages.yml
- group: agent
  href: https://artifacts.apis.io/keller-williams/well-known/keller-williams-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keller-williams-well-known.yml
- group: design
  href: https://artifacts.apis.io/keller-williams/asyncapi/keller-williams-marketplace-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keller-williams-marketplace-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/keller-williams/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keller-williams/arazzo/keller-williams-publish-listing.yml
  title: Publish a KW Worldwide listing
  type: Arazzo
  url: arazzo/keller-williams-publish-listing.yml
- group: agent
  href: https://artifacts.apis.io/keller-williams/llms/keller-williams-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keller-williams-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.kw.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kw.com/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.kw.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kw.com/docs/listingskww/1/overview
- group: other
  title: ''
  type: APICatalog
  url: https://developer.kw.com/apis
- group: start
  title: ''
  type: SignUp
  url: https://share.hsforms.com/2JQHe7zfKRLSo_cXKjy-5nwbg45/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.kw.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.kw.com/privacy-policy
- group: commercial
  title: ''
  type: License
  url: https://developer.kw.com/api-license-agreement
- group: operate
  title: ''
  type: Support
  url: https://developer.kw.com/support
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.kw.com/
- group: company
  title: ''
  type: News
  url: https://kwri.kw.com/
- group: company
  title: ''
  type: Blog
  url: https://outfront.kw.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://outfront.kw.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KWRI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keller-williams-realty
- group: other
  href: https://artifacts.apis.io/keller-williams/privacy/keller-williams-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keller-williams-privacy-policy.yml
created: '2026-07-26'
description: 'Keller Williams Realty, Inc. (KWRI) is an Austin, Texas headquartered residential real estate franchisor and the largest real estate brokerage franchise in the United States by agent count, operating more than 1,000 market centers worldwide through independently owned and operated offices. In the value chain Keller Williams sits at the brokerage and agent-platform layer, not the data-cooperative layer: it franchises brokerages, and it builds and operates KW Command, a proprietary agent operating system for lead, contact, task, listing, opportunity and marketing management, plus the KW Marketplace where third-party vendors sell integrated products to KW agents. Its API posture is real but partner-gated. Keller Williams runs a genuine Apigee-backed developer portal (DevHub) at developer.kw.com with a live gateway at partners.api.kw.com and a sandbox at sandbox.partners.api.kw.com, an OpenID Connect authorization server whose discovery document is publicly readable, and a published
  API License Agreement. Access is not self-serve: a developer must submit a partnership application through the "Apply to Integrate" form, be approved by KWRI, receive a DevHub account, then sign the KW API License Agreement and Terms of Use before receiving an API key and secret. Only one API — KW Worldwide Listings Search — is visible anonymously in the API catalog; the rest of the catalog (Command MC, Contact and Lead Data, Tasks, Opportunity/Deal/ Transaction Data, User/Organization/Role Information, Marketplace Subscription Management, Internal) is behind a SAML member login. On the sector''s central question, Keller Williams carries no RESO posture at all: it is absent from the RESO certification directory, no RESO Web API, Data Dictionary, OData $metadata or Universal Property Identifier reference appears anywhere in its developer portal or specification, and its own listings spec states in its description that the service "is not a substitution for or tied to any Multiple Listings
  Services database records." This is a brokerage''s own listing and CRM data behind a commercial partner agreement, not licensed MLS data behind a certified standard.'
examples:
- key_count: 6
  name: Keller Williams Listings Search Examples
  slug: keller-williams-listings-search-examples
layout: provider
modified: '2026-07-26'
name: Keller Williams
nav: Providers
network: true
overview: 'Keller Williams publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Search API, and 2 more. Tagged areas include Real Estate, United States, Residential Real Estate, Brokerage, and Franchise.


  The Keller Williams catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Keller Williams'' developer surface includes authentication, documentation, getting-started guide, API reference, signup flow, support, product news, and 31 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Keller Williams API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: keller-williams-rules
scopes:
- name: Keller Williams Scopes
  scope_count: 40
  slug: keller-williams-scopes
  summary_line: 40 scopes · authorizationCode/implicit/clientCredentials/tokenExchange/jwtBearer
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.16
  coverage:
    artifact_dirs: 31
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 19.2
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keller-williams/keller-williams-2026-08-07T171117.png
security:
- kind: authentication
  name: Keller Williams Authentication
  slug: keller-williams-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Keller Williams Domain Security
  slug: keller-williams-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Authorize a KW partner application with OpenID Connect
  slug: keller-williams-authorize-partner-app
  url: https://artifacts.apis.io/keller-williams/skills/keller-williams-authorize-partner-app.md
- name: Handle KW Marketplace subscription events
  slug: keller-williams-handle-marketplace-subscriptions
  url: https://artifacts.apis.io/keller-williams/skills/keller-williams-handle-marketplace-subscriptions.md
- name: Create, update and delete a KW Worldwide listing
  slug: keller-williams-manage-listing
  url: https://artifacts.apis.io/keller-williams/skills/keller-williams-manage-listing.md
- name: Search KW Worldwide listings
  slug: keller-williams-search-listings
  url: https://artifacts.apis.io/keller-williams/skills/keller-williams-search-listings.md
slug: keller-williams
tags:
- Real Estate
- United States
- Residential Real Estate
- Brokerage
- Franchise
- Property Listings
- PropTech
- Agent Platform
- CRM
- Partner API
- Marketplace
- Austin Texas
website: https://www.kw.com/
---
