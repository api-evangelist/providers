---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server on the Ascenix dashboard host, protected by Ascenix's own OAuth 2.0 authorization server (authorization code with PKCE, dynamic client registration, dashboard.read
  name: Ascenix Dashboard MCP
  slug: ascenix-dashboard-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/ascenix/authentication/ascenix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ascenix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ascenix/scopes/ascenix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ascenix-scopes.yml
- group: design
  href: https://artifacts.apis.io/ascenix/conformance/ascenix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ascenix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ascenix/well-known/ascenix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ascenix-well-known.yml
- group: other
  href: https://artifacts.apis.io/ascenix/hosts/ascenix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ascenix-hosts.yml
- group: build
  href: https://artifacts.apis.io/ascenix/integrations/ascenix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ascenix-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/ascenix/security/ascenix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascenix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ascenix.co/
- group: start
  title: ''
  type: Login
  url: https://app.ascenix.co/login
- group: auth
  title: ''
  type: Security
  url: https://www.ascenix.co/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ascenix-care/
- group: operate
  title: ''
  type: Support
  url: mailto:support@ascenix.co
created: '2026-12-09'
description: Ascenix is a Toronto-based, Y Combinator-backed company building one interface for running a senior care facility (long-term care and retirement homes). It reads the records a home already keeps in its EHR (PointClickCare, MatrixCare, Yardi), read-only, and automates incident analysis, compliance, MDS reimbursement review, billing checks and staffing, citing HIPAA, PHIPA and PIPEDA. It publishes no public developer API; its dashboard exposes an OAuth-protected MCP server.
image: https://ascenix.co/assets/img/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at dashboard.ascenix.co requiring OAuth.
  name: Company Dashboard MCP
  slug: company-dashboard-mcp
modified: '2026-12-09'
name: Ascenix
nav: Providers
network: true
overview: 'Ascenix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Senior Care, Long-Term Care, Healthcare, and Compliance.


  Ascenix''s developer surface includes authentication, support, and 10 more developer resources.'
plans:
- name: Ascenix Plans Pricing
  plan_count: 0
  slug: ascenix-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Ascenix Rate Limits
  slug: ascenix-rate-limits
scopes:
- name: Ascenix Scopes
  scope_count: 5
  slug: ascenix-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 12.1
      score: 21.1
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ascenix Authentication
  slug: ascenix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ascenix Domain Security
  slug: ascenix-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ascenix
tags:
- Company
- Senior Care
- Long-Term Care
- Healthcare
- Compliance
- Electronic Health Records
- MCP
- Artificial Intelligence
website: https://www.ascenix.co/
---
