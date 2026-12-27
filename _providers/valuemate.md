---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint on the ValueMate app host, advertised by its OAuth 2.0 protected-resource metadata document. It requires a bearer token from ValueMate's Supabase authorization s
  name: ValueMate MCP Server
  slug: valuemate-mcp-server
artifact_total: 6
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.valuemate.ai/
- group: commercial
  href: https://artifacts.apis.io/valuemate/plans/valuemate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valuemate-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/valuemate/authentication/valuemate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valuemate-authentication.yml
- group: design
  href: https://artifacts.apis.io/valuemate/conformance/valuemate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valuemate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/valuemate/llms/valuemate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valuemate-llms.txt
- group: agent
  href: https://artifacts.apis.io/valuemate/well-known/valuemate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valuemate-well-known.yml
- group: other
  href: https://artifacts.apis.io/valuemate/hosts/valuemate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/valuemate-hosts.yml
- group: build
  href: https://artifacts.apis.io/valuemate/integrations/valuemate-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/valuemate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/valuemate/vendors/valuemate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/valuemate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/valuemate/security/valuemate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valuemate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.valuemate.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.valuemate.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.valuemate.ai/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.valuemate.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.valuemate.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.valuemate.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.valuemate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.valuemate.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.valuemate.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.valuemate.ai/api/mcp
  - status: 401
    url: https://dev.valuemate.ai/mcp
  - status: 200
    url: https://valuemate.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: ValueMate, Inc. (Y Combinator) builds ValueMate Studio, AI-assisted appraisal software for licensed US residential appraisers. It carries an assignment from on-site inspection through evidence, MLS and public-record comparable selection, AI-assisted fill with cited sources, UAD validation and export of UAD 3.6 / redesigned URAR and UAD 2.6 reports, with web, iOS and Android apps. Studio is verified by Fannie Mae and Freddie Mac for UAD 3.6. Its sister firm VM Appraisals runs on it. ValueMate states there is no public API for report data; an OAuth-protected MCP endpoint is advertised on app.valuemate.ai.
image: https://www.valuemate.ai/social/valuemate-link-preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.valuemate.ai over streamable HTTP requiring OAuth.
  name: ValueMate MCP Server
  slug: valuemate-mcp-server
modified: '2026-12-24'
name: ValueMate
nav: Providers
network: true
overview: 'ValueMate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Appraisal, Mortgage, and Artificial Intelligence.


  ValueMate''s developer surface includes documentation, authentication, engineering blog, pricing, signup flow, and 14 more developer resources.'
plans:
- name: ValueMate Plans Pricing
  plan_count: 2
  slug: valuemate-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: ValueMate Rate Limits
  slug: valuemate-rate-limits
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    base: 24.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ValueMate Authentication
  slug: valuemate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ValueMate Domain Security
  slug: valuemate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valuemate
tags:
- Company
- Real Estate
- Appraisal
- Mortgage
- Artificial Intelligence
- Property Valuation
- MCP
website: https://www.valuemate.ai/
---
