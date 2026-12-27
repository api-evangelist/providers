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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: RESTCONF (RFC 8040) API on the Curity Identity Server admin service for reading and changing the full server configuration; served by each self-hosted deployment.
  name: Curity RESTCONF Admin API
  slug: restconf-admin-api
- description: GraphQL APIs exposed by the Curity Identity Server for user management and dynamic client (DCR) management, protected by OAuth access tokens.
  name: Curity GraphQL APIs
  slug: graphql-apis
- description: SCIM 2.0 user provisioning endpoints served by the Curity Identity Server user management service.
  name: Curity SCIM 2.0 API
  slug: scim-2.0-api
- description: Standard OAuth 2.0 and OpenID Connect endpoints (authorize, token, introspection, userinfo, revocation, dynamic registration, discovery) served by the Curity Identity Server token service.
  name: Curity OAuth and OpenID Connect
  slug: oauth-and-openid-connect
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/curity/integrations/curity-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/curity-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.curity.io/
- group: agent
  href: https://artifacts.apis.io/curity/llms/curity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curity-llms.txt
- group: other
  href: https://artifacts.apis.io/curity/hosts/curity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curity-hosts.yml
- group: auth
  href: https://artifacts.apis.io/curity/security/curity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/curity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/curity/security/curity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curity.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.curity.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.curity.io/
- group: company
  title: ''
  type: Blog
  url: https://curity.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://curity.io/resources/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://curity.io/resources/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/curityio
- group: company
  title: ''
  type: Newsroom
  url: https://curity.io/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://curity.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curity.io/resources/learn/privacy-and-gdpr/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.curity.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curity.io/terms-of-service/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://curity.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/curity/terms/curity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curity/compliance/curity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/curity-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/curityio/curity-plugin-sdk-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/curityio/oauth-developer-skills
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://curity.io
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Curity is a Stockholm-based identity company whose Curity Identity Server is a self-hosted OAuth 2.0 and OpenID Connect server. Its interfaces are the standard OAuth/OIDC endpoints, a RESTCONF administration API, GraphQL user and client management APIs, and SCIM 2.0 user provisioning, all served by each customer deployment rather than a Curity-hosted base URL.
image: https://curity.io/images/open-graph/homepage-sharing-image.jpg?v=20260618
layout: provider
modified: '2026-10-13'
name: Curity
nav: Providers
network: true
overview: 'Curity is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, OAuth, OpenID Connect, and Authorization.


  Curity''s developer surface includes documentation, engineering blog, changelog, getting-started guide, pricing, and 18 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 28.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 28.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curity/curity-2026-11-03T125905.png
security:
- kind: domain-security
  name: Curity Domain Security
  slug: curity-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Curity Trust Center
  slug: curity-trust-center
  summary_line: SOC 2, ISO 27001
slug: curity
tags:
- Company
- Identity
- OAuth
- OpenID Connect
- Authorization
- API Security
- Authentication
website: https://curity.io
---
