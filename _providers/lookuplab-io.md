---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://lookuplab.io/api/v1
  baseurl_source: declared
  description: REST API for phone carrier, line type, porting and caller-name (CNAM) lookups, email syntax and domain checks, IP geolocation and proxy/VPN/Tor signals, and MX, SPF, DMARC and DKIM record checks. Requ
  name: LookupLab API
  slug: lookuplab-api
- description: Remote streamable-HTTP MCP server exposing the phone_lookup, email_verify, ip_lookup and dns_check tools against a LookupLab account, authenticated with an API key header or OAuth 2.0 with explicit ac
  name: LookupLab MCP Server
  slug: lookuplab-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/lookuplab-io/rate-limits/lookuplab-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lookuplab-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lookuplab-io/plans/lookuplab-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lookuplab-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lookuplab-io/conventions/lookuplab-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lookuplab-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lookuplab-io/conventions/lookuplab-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lookuplab-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lookuplab-io/authentication/lookuplab-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lookuplab-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lookuplab-io/scopes/lookuplab-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lookuplab-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/lookuplab-io/lifecycle/lookuplab-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lookuplab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lookuplab-io/errors/lookuplab-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lookuplab-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lookuplab-io/conformance/lookuplab-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lookuplab-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lookuplab-io/mcp/lookuplab-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lookuplab-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lookuplab-io/well-known/lookuplab-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lookuplab-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lookuplab-io/hosts/lookuplab-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lookuplab-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/lookuplab-io/integrations/lookuplab-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lookuplab-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/lookuplab-io/security/lookuplab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lookuplab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lookuplab.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lookuplab.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://lookuplab.io/docs/
- group: build
  title: ''
  type: Postman
  url: https://lookuplab.io/workflows/lookuplab.postman_collection.json
- group: commercial
  title: ''
  type: Pricing
  url: https://lookuplab.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lookuplab.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lookuplab.io/terms/
- group: start
  title: ''
  type: SignUp
  url: https://lookuplab.io/signup/
- group: operate
  title: ''
  type: Support
  url: https://lookuplab.io/contact/
- group: build
  title: ''
  type: Integrations
  url: https://lookuplab.io/integrations/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/PpiNeaPpLe/lookuplab-integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lookuplab.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://lookuplab.io/privacy/
created: '2026-12-25'
description: LookupLab, operated by Everyday Software, is a phone, email, IP and DNS lookup service. Its REST API at https://lookuplab.io/api/v1 returns JSON for phone carrier, line type, porting and optional caller-name (CNAM) checks, email syntax, MX, disposable and role-account checks, IP geolocation and proxy/VPN/Tor signals, and MX, SPF, DMARC and DKIM record checks, billed in prepaid or monthly credits. The same four checks are exposed as a remote MCP server at https://lookuplab.io/api/mcp with API-key or OAuth access, plus a browser CSV list checker and Zapier, Make and n8n recipes.
layout: provider
mcp_servers:
- description: Remote MCP server at lookuplab.io over streamable HTTP requiring an API key; 4 tools listed.
  name: LookupLab MCP Server
  slug: lookuplab
modified: '2026-12-25'
name: LookupLab
nav: Providers
network: true
overview: 'LookupLab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Phone Validation, Carrier Lookup, Email Verification, and IP Geolocation.


  LookupLab''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, and 21 more developer resources.'
plans:
- name: LookupLab Plans Pricing
  plan_count: 6
  slug: lookuplab-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 6
  name: LookupLab Rate Limits
  slug: lookuplab-io-rate-limits
scopes:
- name: LookupLab Scopes
  scope_count: 1
  slug: lookuplab-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 20.4
      score: 30.3
      weight: 0.15
    base: 32.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 65.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LookupLab Authentication
  slug: lookuplab-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LookupLab Domain Security
  slug: lookuplab-io-domain-security
  summary_line: TLSv1.3
slug: lookuplab-io
tags:
- Company
- Phone Validation
- Carrier Lookup
- Email Verification
- IP Geolocation
- DNS
- MCP
- Lead Data Quality
website: https://lookuplab.io/
---
