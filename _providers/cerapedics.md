---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An OAuth-protected Model Context Protocol (MCP) server operated by Cerapedics at mcp.cerapedics.com. The endpoint publishes RFC 9728 protected-resource metadata and RFC 8414 authorization-server metad
  name: Cerapedics MCP Server
  slug: cerapedics-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.cerapedics.com/
- group: agent
  href: https://artifacts.apis.io/cerapedics/mcp/cerapedics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cerapedics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cerapedics/well-known/cerapedics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cerapedics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cerapedics/authentication/cerapedics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cerapedics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cerapedics/scopes/cerapedics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cerapedics-scopes.yml
- group: design
  href: https://artifacts.apis.io/cerapedics/conformance/cerapedics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cerapedics-conformance.yml
- group: design
  href: https://artifacts.apis.io/cerapedics/errors/cerapedics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cerapedics-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/cerapedics/security/cerapedics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerapedics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cerapedics/llms/cerapedics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cerapedics-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.cerapedics.com/news-and-events/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cerapedics.com/rss.xml
- group: operate
  title: ''
  type: Contact
  url: https://www.cerapedics.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cerapedics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cerapedics.com/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://www.cerapedics.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cerapedics
- group: company
  title: ''
  type: Twitter
  url: https://x.com/CerapedicsInc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cerapedics_stock/
- group: other
  href: https://artifacts.apis.io/cerapedics/privacy/cerapedics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerapedics-privacy-policy.yml
created: '2026-08-02'
description: Cerapedics is a global, commercial-stage orthobiologics company headquartered in Westminster, Colorado, that develops and commercializes bone repair products built on its proprietary P-15 synthetic small peptide technology — an osteogenic cell-binding peptide discovered in 1996. Its FDA premarket-approved (PMA) products are i-FACTOR Peptide Enhanced Bone Graft, approved in 2015 for single-level anterior cervical discectomy and fusion (ACDF), and PearlMatrix P-15 Peptide Enhanced Bone Graft, approved in 2025 for single-level transforaminal lumbar interbody fusion (TLIF). Cerapedics publishes no public developer program, OpenAPI definition or SDKs; the only machine-readable surface discovered by the API Evangelist enrichment pipeline is an OAuth-protected Model Context Protocol (MCP) server at mcp.cerapedics.com, gated behind the company's Microsoft Entra ID tenant.
image: https://www.cerapedics.com/sites/default/files/styles/large/public/2024-11/cerapedics-logo_0.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cerapedics.com over HTTP.
  name: Cerapedics MCP Server
  slug: cerapedics
modified: '2026-08-02'
name: Cerapedics
nav: Providers
network: true
overview: 'Cerapedics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Orthopedics, Orthobiologics, and Bone Graft.


  Cerapedics'' developer surface includes authentication, engineering blog, and 17 more developer resources.'
random_paper: 3
scopes:
- name: Cerapedics Scopes
  scope_count: 4
  slug: cerapedics-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 16.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cerapedics/cerapedics-2026-08-07T163308.png
security:
- kind: authentication
  name: Cerapedics Authentication
  slug: cerapedics-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cerapedics Domain Security
  slug: cerapedics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cerapedics
tags:
- Company
- Medical Devices
- Orthopedics
- Orthobiologics
- Bone Graft
- Spine Surgery
- Healthcare
- Life Sciences
- MCP
website: https://www.cerapedics.com/
---
