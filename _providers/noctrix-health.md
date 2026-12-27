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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live Model Context Protocol server operated by Noctrix Health on the Nidra product site. Discovered anonymously from RFC 9728 OAuth 2.0 Protected Resource Metadata at https://nidrarls.com/.well-know
  name: Nidra MCP Server
  slug: nidra-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/noctrix-health/security/noctrix-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noctrix-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noctrixhealth.com/
- group: other
  title: ''
  type: ProductSite
  url: https://nidrarls.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.resmed.com/
- group: operate
  title: ''
  type: Support
  url: https://nidrarls.com/patient-support/
- group: commercial
  title: ''
  type: Pricing
  url: https://nidrarls.com/cost/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nidrarls.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nidrarls.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/noctrix-health/llms/noctrix-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noctrix-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/noctrix-health/mcp/noctrix-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noctrix-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/noctrix-health/well-known/noctrix-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noctrix-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/noctrix-health/authentication/noctrix-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noctrix-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noctrix-health/scopes/noctrix-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/noctrix-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/noctrix-health/conformance/noctrix-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noctrix-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/noctrix-health/conventions/noctrix-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noctrix-health-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/noctrix-health/plans/noctrix-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noctrix-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/noctrix-health/rate-limits/noctrix-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noctrix-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noctrix-health/terms/noctrix-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noctrix-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noctrix-health/privacy/noctrix-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noctrix-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noctrix-health/eligibility/noctrix-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noctrix-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/noctrix-health/data-license/noctrix-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noctrix-health-data-license.yml
created: '2026-08-26'
description: 'Noctrix Health, Inc. is a Pleasanton, California medical device company that develops drug-free wearable neurostimulation therapies for chronic neurological conditions. Its product is the Nidra Tonic Motor Activation (TOMAC) System, a prescription pair of lower-leg devices that stimulate the peroneal nerves to suppress the symptoms of medication-refractory moderate-to-severe Restless Legs Syndrome and improve sleep quality; the NTX100 received FDA De Novo marketing authorization in April 2023 after a 2020 Breakthrough Device Designation. Noctrix was acquired by Resmed and became a wholly owned subsidiary on 1 June 2026. The company runs no developer program and publishes no OpenAPI, SDK or API reference, but the Nidra product site is deliberately agent-ready: it serves a hand-authored llms.txt with markdown twins of every key page, opts AI crawlers in via robots.txt, and runs a live OAuth-protected Model Context Protocol server discoverable through RFC 8414 and RFC 9728 well-known
  metadata.'
image: https://nidrarls.com/themes/nidra/assets/img/nidra-logo.png
layout: provider
mcp_servers:
- description: Noctrix Health runs a live Model Context Protocol server on the Nidra product site (nidrarls.com). It was discovered from RFC 9728 OAuth 2.0 Protected Resource Metadata served anonymously at /.well-kn
  name: Nidra MCP Server
  slug: nidra-mcp-server
modified: '2026-08-26'
name: Noctrix Health
nav: Providers
network: true
overview: 'Noctrix Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Devices, Digital Health, and Sleep.


  Noctrix Health''s developer surface includes support, pricing, authentication, and 18 more developer resources.'
plans:
- name: Noctrix Health Plans Pricing
  plan_count: 0
  slug: noctrix-health-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Noctrix Health Rate Limits
  slug: noctrix-health-rate-limits
scopes:
- name: Noctrix Health Scopes
  scope_count: 1
  slug: noctrix-health-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance:
    conformance: first-party
    mcp: site-plugin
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
screenshot: https://apis.io/screenshots/noctrix-health/noctrix-health-2026-09-02T150800.png
security:
- kind: authentication
  name: Noctrix Health Authentication
  slug: noctrix-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Noctrix Health Domain Security
  slug: noctrix-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noctrix-health
tags:
- Company
- Health
- Medical Devices
- Digital Health
- Sleep
- Neurology
- Neurostimulation
- Wearables
- MCP
- Agent Readiness
website: https://noctrixhealth.com/
---
