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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The API surface behind Synergy, AccessFintech's post-trade collaboration network. The shipped web client calls a GraphQL endpoint at https://api.accessfintech.com/gql (operation name mirrored into the
  name: Synergy Platform API
  slug: synergy-platform-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.accessfintech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.accessfintech.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.accessfintech.com/contact/
- group: start
  title: ''
  type: Login
  url: https://login.accessfintech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accessfintech.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accessfintech
- group: auth
  href: https://artifacts.apis.io/accessfintech/authentication/accessfintech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accessfintech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/accessfintech/scopes/accessfintech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/accessfintech-scopes.yml
- group: agent
  href: https://artifacts.apis.io/accessfintech/well-known/accessfintech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accessfintech-well-known.yml
- group: design
  href: https://artifacts.apis.io/accessfintech/conformance/accessfintech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accessfintech-conformance.yml
- group: design
  href: https://artifacts.apis.io/accessfintech/conventions/accessfintech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accessfintech-conventions.yml
- group: build
  href: https://artifacts.apis.io/accessfintech/packages/accessfintech-packages.yml
  title: ''
  type: Packages
  url: packages/accessfintech-packages.yml
- group: agent
  href: https://artifacts.apis.io/accessfintech/llms/accessfintech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accessfintech-llms.txt
- group: auth
  href: https://artifacts.apis.io/accessfintech/security/accessfintech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accessfintech-domain-security.yml
- group: other
  href: https://artifacts.apis.io/accessfintech/privacy/accessfintech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accessfintech-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: 'The Synergy API is real and reachable — the shipped web client calls GraphQL at https://api.accessfintech.com/gql — but AccessFintech publishes no developer site at all: api.accessfintech.com answers every unknown path with the same 4700-byte React shell, /api/docs returns a bare 401, and anonymous GraphQL introspection is refused with a 403 at the CloudFront edge, so the contract is readable only with an onboarded member''s session.'
  evidence:
  - status: 403
    url: https://api.accessfintech.com/gql
  - status: 401
    url: https://api.accessfintech.com/api/docs
  - status: 403
    url: https://api.accessfintech.com/openapi.json
  - status: 404
    url: https://www.accessfintech.com/developers/
  - status: 200
    url: https://login.accessfintech.com/.well-known/openid-configuration
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: 'AccessFintech operates Synergy, a post-trade data and workflow network for capital markets that connects buy-side firms, broker-dealers, custodians, hedge funds, order management systems and vendors onto a shared view of trade, settlement and collateral data. The platform normalizes fragmented data across securities, derivatives and alternatives, detects breaks and exceptions across counterparties, and lets the parties to a trade resolve them collaboratively on a single record instead of by email and reconciliation files. AccessFintech describes Synergy as API-first, with bi-directional integrations, ingestion of JSON, XML, CSV and delimited text over push or pull, and Snowflake-native data sharing on AWS. The API surface is not self-serve: the Synergy application and its GraphQL and REST endpoints sit behind an Okta-backed customer login at login.accessfintech.com, and no public developer portal, reference or machine-readable specification is published.'
image: https://www.accessfintech.com/wp-content/uploads/2026/05/favicon.png
layout: provider
modified: '2026-08-06'
name: AccessFintech
nav: Providers
network: true
overview: 'AccessFintech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Post-Trade, and Settlement.


  AccessFintech''s developer surface includes engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 3
scopes:
- name: AccessFintech Scopes
  scope_count: 7
  slug: accessfintech-scopes
  summary_line: 7 scopes · authorizationCode/implicit/deviceCode
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 17.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 19.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accessfintech/accessfintech-2026-08-07T160758.png
security:
- kind: authentication
  name: AccessFintech Authentication
  slug: accessfintech-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: AccessFintech Domain Security
  slug: accessfintech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: accessfintech
tags:
- Company
- Financial Services
- Capital Markets
- Post-Trade
- Settlement
- Data Networks
- Reconciliation
- Fintech
- GraphQL
website: https://www.accessfintech.com/
---
