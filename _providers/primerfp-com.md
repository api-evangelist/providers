---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PrimeRFP Scout API provides access to federal market intelligence data, including award announcements, contract details, NAICS classifications, and agency information.
  name: Scout API
  slug: scout-api
- baseURL: https://mcp.primerfp.com
  baseurl_source: declared
  description: 'PrimeRFP API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PrimeRFP API
  slug: primerfp-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/primerfp-com/plans/primerfp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/primerfp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/primerfp-com/rules/primerfp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/primerfp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/primerfp-com/json-ld/primerfp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/primerfp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/primerfp-com/vocabulary/primerfp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/primerfp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/primerfp-com/data-model/primerfp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/primerfp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/primerfp-com/authentication/primerfp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primerfp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/primerfp-com/conformance/primerfp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/primerfp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/primerfp-com/llms/primerfp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primerfp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/primerfp-com/well-known/primerfp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/primerfp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/primerfp-com/hosts/primerfp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/primerfp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/primerfp-com/vendors/primerfp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/primerfp-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://primerfp.com/integrations/webhook
- group: company
  title: ''
  type: Newsroom
  url: https://primerfp.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.primerfp.com/mcp/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.primerfp.com/
- group: auth
  href: https://artifacts.apis.io/primerfp-com/scopes/primerfp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/primerfp-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/primerfp-com/security/primerfp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primerfp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primerfp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://primerfp.com/pricing
- group: company
  title: ''
  type: About
  url: https://primerfp.com/about
- group: company
  title: ''
  type: Blog
  url: https://primerfp.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://primerfp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primerfp.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://primerfp.com/contact
coverage:
  checked: '2026-11-21'
  detail: Docs page https://docs.primerfp.com/api/overview/ returns HTML but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.primerfp.com/api/overview/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PrimeRFP provides a federal market intelligence platform that analyzes expiring contracts, incumbent histories, and competitive positions. The Scout service offers real‑time data on award announcements, contract details, NAICS classifications, and agency intel, helping teams quickly assess opportunities and prepare proposals. Based in McLean, VA, PrimeRFP serves a distributed U.S. team and integrates with MCP and other data sources to deliver actionable insights for federal business development.
json_schemas:
- name: GetWellKnownOauthAuthorizationServerResponse
  property_count: 7
  slug: primerfp-com-get-well-known-oauth-authorization-server-response
- name: PostApiBriefRequestRequest
  property_count: 6
  slug: primerfp-com-post-api-brief-request-request
- name: PostApiBriefRequestResponse
  property_count: 4
  slug: primerfp-com-post-api-brief-request-response
- name: PostOauthTokenResponse
  property_count: 4
  slug: primerfp-com-post-oauth-token-response
jsonld:
- class_count: 4
  name: Primerfp Com Context
  property_count: 21
  slug: primerfp-com-context
layout: provider
modified: '2026-11-21'
name: PrimeRFP
nav: Providers
network: true
overview: 'PrimeRFP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Federal, Intelligence, Market Research, Software-as-a-Service, and Analytics.


  The PrimeRFP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PrimeRFP''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: PrimeRFP Plans Pricing
  plan_count: 2
  slug: primerfp-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: PrimeRFP API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: primerfp-com-rules
scopes:
- name: PrimeRFP Scopes
  scope_count: 1
  slug: primerfp-com-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 13.3
      score: 28.0
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PrimeRFP Authentication
  slug: primerfp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PrimeRFP Domain Security
  slug: primerfp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: primerfp-com
tags:
- Federal
- Intelligence
- Market Research
- Software-as-a-Service
- Analytics
website: https://primerfp.com/
---
