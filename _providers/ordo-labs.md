---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Ordo application that labs log into at app.ordolabs.ai. It publishes OAuth 2.0 authorization-server metadata (authorization code with PKCE, refresh tokens, dynamic client registration) and a prote
  name: Ordo Workspace
  slug: ordo-workspace
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/ordo-labs/llms/ordo-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ordo-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/ordo-labs/well-known/ordo-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ordo-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/ordo-labs/hosts/ordo-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ordo-labs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ordo-labs/security/ordo-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordo-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ordolabs.ai/
- group: company
  title: ''
  type: Blog
  url: https://ordolabs.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ordolabs.ai/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordolabs.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ordolabs.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://ordolabs.ai/llms.txt
coverage:
  checked: '2026-12-23'
  detail: Ordo publishes no API documentation; its only machine surfaces are on the customer application host app.ordolabs.ai, where an undocumented /mcp path answers 401 behind OAuth (with protected-resource and authorization-server metadata served), and ordolabs.ai/api/graphql and /api/mcp answer 401 to every request.
  evidence:
  - status: 401
    url: https://app.ordolabs.ai/mcp
  - status: 200
    url: https://app.ordolabs.ai/.well-known/oauth-protected-resource
  - status: 200
    url: https://app.ordolabs.ai/.well-known/oauth-authorization-server
  - status: 401
    url: https://ordolabs.ai/api/graphql
  - status: 404
    url: https://ordolabs.ai/docs
  - status: 200
    url: https://ordolabs.ai/llms.txt
  reason: auth-required
  state: gated
created: '2026-12-23'
description: Ordo Labs, a Y Combinator-backed company founded by a team from KTH in Stockholm, builds Ordo, an AI workspace for regulated laboratories working under GMP, GLP, 21 CFR Part 11 and EU GMP Annex 11. Ordo takes raw instrument exports and documents, runs SOP-defined QC checks, drafts reports in the lab's own templates with every value traced to its source file, and takes them through review and per-position electronic signature with an exportable audit trail. It is hosted in the EU or the US at the customer's choice. No public API documentation is published; the Ordo application host serves OAuth authorization-server and protected-resource metadata.
image: https://ordolabs.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Ordo Labs
nav: Providers
network: true
overview: 'Ordo Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Laboratory, Life Sciences, and Quality Control.


  Ordo Labs'' developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Ordo Labs Plans Pricing
  plan_count: 0
  slug: ordo-labs-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Ordo Labs Rate Limits
  slug: ordo-labs-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ordo Labs Authentication
  slug: ordo-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ordo Labs Domain Security
  slug: ordo-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ordo-labs
tags:
- Company
- Artificial Intelligence
- Laboratory
- Life Sciences
- Quality Control
- Compliance
- GxP
- Reporting
website: https://ordolabs.ai/
---
