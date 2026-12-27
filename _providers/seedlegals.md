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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://seedlegals.com/feed/
- group: company
  title: ''
  type: Website
  url: https://seedlegals.com
- group: commercial
  title: ''
  type: Pricing
  url: https://seedlegals.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://seedlegals.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://seedlegals.com/us/talk-to-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seedlegals.com/us/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seedlegals.com/us/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://app.seedlegals.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.seedlegals.com/login
- group: agent
  href: https://artifacts.apis.io/seedlegals/mcp/seedlegals-mcp.yml
  title: SeedLegals MCP Server
  type: MCPServer
  url: mcp/seedlegals-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seedlegals/llms/seedlegals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seedlegals-llms.txt
- group: agent
  href: https://artifacts.apis.io/seedlegals/well-known/seedlegals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seedlegals-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seedlegals/authentication/seedlegals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seedlegals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/seedlegals/scopes/seedlegals-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/seedlegals-scopes.yml
- group: design
  href: https://artifacts.apis.io/seedlegals/conformance/seedlegals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seedlegals-conformance.yml
- group: auth
  href: https://artifacts.apis.io/seedlegals/security/seedlegals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seedlegals-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/seedlegals/terms/seedlegals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seedlegals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seedlegals/privacy/seedlegals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seedlegals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seedlegals/eligibility/seedlegals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seedlegals-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seedlegals/data-license/seedlegals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seedlegals-data-license.yml
created: '2026-07-17'
description: SeedLegals is a legal-technology platform that helps startups, founders and investors handle their company legals end to end — from incorporation and cap table management through fundraising (SEIS/EIS, SAFEs, priced rounds, agile funding top-ups), share options and team agreements, to R&D tax credit claims and ongoing compliance. Trusted by 60,000+ startups and investors across the UK, France and the US, it replaces traditional law-firm workflows with guided, self-serve document generation plus expert support. SeedLegals does not publish a public REST/OpenAPI developer program, but it operates a hosted, OAuth-protected Model Context Protocol (MCP) server at api.seedlegals.com/mcp and a FusionAuth-based OpenID Connect identity provider, both discoverable via standard OAuth/OIDC well-known metadata.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seedlegals.png
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server operated by SeedLegals at https://api.seedlegals.com/mcp. Discovered via RFC 8414 OAuth Authorization Server Metadata and RFC 9728 OAuth Protected Resource Metadat
  name: SeedLegals MCP Server
  slug: seedlegals
modified: '2026-10-06'
name: SeedLegals
nav: Providers
network: true
overview: 'SeedLegals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Legal Tech, Startups, and Fundraising.


  SeedLegals'' developer surface includes pricing, engineering blog, support, signup flow, authentication, and 15 more developer resources.'
random_paper: 9
scopes:
- name: SeedLegals Scopes
  scope_count: 7
  slug: seedlegals-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seedlegals/seedlegals-2026-09-02T154736.png
security:
- kind: authentication
  name: SeedLegals Authentication
  slug: seedlegals-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: SeedLegals Domain Security
  slug: seedlegals-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: seedlegals
tags:
- Company
- Business Applications
- Legal Tech
- Startups
- Fundraising
- Cap Table
- Equity
- Compliance
- MCP
website: https://seedlegals.com
---
