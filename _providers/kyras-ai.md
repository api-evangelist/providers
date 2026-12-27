---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kyras provides data analytics for e‑commerce merchants via its platform.
  name: Kyras API
  slug: kyras-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kyras-ai/well-known/kyras-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kyras-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kyras-ai/hosts/kyras-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kyras-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyras-ai/vendors/kyras-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kyras-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.kyras.ai/mentions-legales
- group: start
  title: ''
  type: SignUp
  url: https://app.kyras.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.kyras.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://kyras.ai/blog/
- group: auth
  href: https://artifacts.apis.io/kyras-ai/security/kyras-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyras-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kyras.ai/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://kyras.ai/openapi.json
  - status: 0
    url: https://api.kyras.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kyras provides data analytics for e‑commerce merchants, delivering weekly sourced answers, alerts, and growth recommendations. Their platform integrates with Google Analytics, Meta Ads, Shopify, and other tools, offering a MER calculator, marketing mix analysis, and automated insights to help merchants optimize revenue and advertising spend.
image: https://kyras.ai/og.png
layout: provider
modified: '2026-11-14'
name: Kyras
nav: Providers
network: true
overview: 'Kyras is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E‑commerce Analytics and Google Analytics 4.


  Kyras'' developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyras-ai/kyras-ai-2026-12-08T223715.png
security:
- kind: domain-security
  name: Kyras Domain Security
  slug: kyras-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kyras-ai
tags:
- E‑commerce Analytics
- Google Analytics 4
website: https://kyras.ai/
---
