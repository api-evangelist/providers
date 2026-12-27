---
access_model:
  confidence: high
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint for Overheard, advertised by Overheard's OAuth protected-resource metadata. It requires an OAuth 2.0 bearer token issued after signing in to Overheard; anonymous
  name: Overheard MCP Server
  slug: overheard-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/overheard/plans/overheard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overheard-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/overheard/authentication/overheard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overheard-authentication.yml
- group: auth
  href: https://artifacts.apis.io/overheard/scopes/overheard-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/overheard-scopes.yml
- group: agent
  href: https://artifacts.apis.io/overheard/well-known/overheard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overheard-well-known.yml
- group: other
  href: https://artifacts.apis.io/overheard/hosts/overheard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overheard-hosts.yml
- group: other
  href: https://artifacts.apis.io/overheard/vendors/overheard-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overheard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/overheard/security/overheard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overheard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withoverheard.com
- group: commercial
  title: ''
  type: Pricing
  url: https://withoverheard.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withoverheard.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withoverheard.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://withoverheard.com/security
- group: other
  title: ''
  type: Subprocessors
  url: https://withoverheard.com/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://withoverheard.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.withoverheard.com/api/mcp
  - status: 200
    url: https://withoverheard.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Overheard (Unidata Labs, Inc.) is a Y Combinator-backed AI customer research platform. Teams tell it what they are deciding; it drafts a study plan, its AI voice interviewer talks with the team's own customers or research-panel participants in the browser, and it returns a readout with a clear recommendation and the quotes, counts and recorded clips behind each finding. Overheard exposes a remote Model Context Protocol (MCP) endpoint on app.withoverheard.com protected by OAuth 2.0 sign-in.
image: https://withoverheard.com/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.withoverheard.com over HTTP requiring OAuth.
  name: Overheard
  slug: overheard
modified: '2026-12-23'
name: Overheard
nav: Providers
network: true
overview: 'Overheard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Research, User Research, AI Interviews, and Voice AI.


  Overheard''s developer surface includes authentication, pricing, and 12 more developer resources.'
plans:
- name: Overheard Plans Pricing
  plan_count: 2
  slug: overheard-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Overheard Rate Limits
  slug: overheard-rate-limits
scopes:
- name: Overheard Scopes
  scope_count: 5
  slug: overheard-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 17.9
      score: 38.5
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Overheard Authentication
  slug: overheard-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Overheard Domain Security
  slug: overheard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overheard
tags:
- Company
- Customer Research
- User Research
- AI Interviews
- Voice AI
- Market Research
- MCP
website: https://withoverheard.com
---
