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
  - rate-limits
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
- description: The hosted, remote Model Context Protocol server through which peopleIX exposes a customer's People Intelligence knowledge layer to agents such as Claude, ChatGPT and Copilot. A JSON-RPC POST to https
  name: peopleIX MCP
  slug: peopleix-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/peopleix/mcp/peopleix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peopleix-mcp.yml
- group: auth
  href: https://artifacts.apis.io/peopleix/authentication/peopleix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peopleix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peopleix/scopes/peopleix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peopleix-scopes.yml
- group: agent
  href: https://artifacts.apis.io/peopleix/well-known/peopleix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peopleix-well-known.yml
- group: design
  href: https://artifacts.apis.io/peopleix/conventions/peopleix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peopleix-conventions.yml
- group: design
  href: https://artifacts.apis.io/peopleix/lifecycle/peopleix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peopleix-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/peopleix/packages/peopleix-packages.yml
  title: ''
  type: Packages
  url: packages/peopleix-packages.yml
- group: commercial
  href: https://artifacts.apis.io/peopleix/plans/peopleix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peopleix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peopleix/rate-limits/peopleix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peopleix-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/peopleix/security/peopleix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peopleix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peopleix.com
- group: company
  title: ''
  type: Blog
  url: https://www.peopleix.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.peopleix.com/en/auth/sign-in
- group: operate
  title: ''
  type: Support
  url: mailto:contact@peopleix.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peopleix.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://www.peopleix.com/imprint
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peopleIX
- group: build
  title: ''
  type: Integrations
  url: https://www.peopleix.com/integrations
- group: agent
  href: https://artifacts.apis.io/peopleix/llms/peopleix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peopleix-llms.txt
- group: design
  href: https://artifacts.apis.io/peopleix/conformance/peopleix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peopleix-conformance.yml
- group: auth
  href: https://artifacts.apis.io/peopleix/security/peopleix-trust-center.yml
  title: ''
  type: Compliance
  url: security/peopleix-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.peopleix.com
- group: other
  href: https://artifacts.apis.io/peopleix/privacy/peopleix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peopleix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peopleix/compliance/peopleix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/peopleix-compliance.yml
created: '2026-07-17'
description: peopleIX is a People Intelligence platform for HR leaders, built and operated by peopleIX GmbH in Cologne, Germany (founded 2022). It integrates 100+ HR systems (HRIS, ATS, LMS, payroll) and pairs an AI Data Analyst (people analytics — the "what") with AI-led conversations across the workforce (conversation intelligence — the "why") to answer hard workforce questions in hours rather than months. Each engagement leaves a persistent, queryable knowledge layer the customer keeps. That knowledge layer is exposed to agents through a real, hosted, remote MCP server at https://app.peopleix.com/mcp — confirmed live, OAuth 2.1-gated (PKCE S256, dynamic client registration, Clerk-backed), and advertised through RFC 8414 and RFC 9728 discovery documents the application host serves anonymously. peopleIX publishes no OpenAPI, no REST developer portal, and no SDK; the MCP endpoint is the entire developer-facing surface, and its tool inventory sits behind customer authentication. The service
  is EU-resident end-to-end, GDPR compliant and ISO 27001 certified with a Vanta-hosted trust center at https://trust.peopleix.com, and never trains on customer data. Backed by Earlybird, neoteq ventures, ts ventures, and business angels.
image: https://www.peopleix.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at app.peopleix.com over streamable HTTP.
  name: peopleIX MCP
  slug: peopleix-mcp
modified: '2026-08-14'
name: Peopleix
nav: Providers
network: true
overview: 'Peopleix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, People Analytics, People Intelligence, and Conversation Intelligence.


  Peopleix''s developer surface includes authentication, engineering blog, support, and 21 more developer resources.'
plans:
- name: Peopleix Plans Pricing
  plan_count: 0
  slug: peopleix-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Peopleix Rate Limits
  slug: peopleix-rate-limits
scopes:
- name: Peopleix Scopes
  scope_count: 2
  slug: peopleix-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 18.8
      score: 29.0
      weight: 0.15
    base: 21.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peopleix/peopleix-2026-09-02T151023.png
security:
- kind: authentication
  name: Peopleix Authentication
  slug: peopleix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Peopleix Domain Security
  slug: peopleix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Peopleix Trust Center
  slug: peopleix-trust-center
  summary_line: ISO 27001, GDPR
slug: peopleix
tags:
- Company
- Human Resources
- People Analytics
- People Intelligence
- Conversation Intelligence
- Workforce Analytics
- Artificial Intelligence
- MCP
- Germany
website: https://www.peopleix.com
---
