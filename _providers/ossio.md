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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An OAuth-protected Model Context Protocol server mounted on OSSIO''s WordPress corporate site at /wp-json/mcp/mcp-oauth-server, discoverable through the site''s RFC 9728 protected-resource document. It '
  name: OSSIO Site MCP Server
  slug: ossio-site-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://ossio.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ossio.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ossio.io/ossio-sms-terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://ossio.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://ossio.io/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://ossio.io/feed/
- group: agent
  href: https://artifacts.apis.io/ossio/well-known/ossio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ossio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ossio/llms/ossio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ossio-llms.txt
- group: design
  href: https://artifacts.apis.io/ossio/conformance/ossio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ossio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ossio/security/ossio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ossio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ossio/plans/ossio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ossio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ossio/rate-limits/ossio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ossio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ossio/terms/ossio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ossio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ossio/privacy/ossio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ossio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ossio/eligibility/ossio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ossio-eligibility.yml
created: '2026-08-26'
description: 'OSSIO is an orthopedic fixation medical device company headquartered in Woburn, Massachusetts and founded in Israel in 2014. It develops and sells OSSIOfiber, a bio-integrative, metal-free implant material used for screws, suture anchors, staples, bone pins and trimmable fixation nails in foot and ankle, hand and wrist, sports medicine and pediatric procedures. OSSIO ships physical implants, not software, and publishes no developer program, no product API and no OpenAPI. Its one machine-readable surface is the corporate website itself: ossio.io runs WordPress with the MCP Adapter installed, exposing an OAuth-protected Model Context Protocol server plus RFC 8414 and RFC 9728 metadata documents at /.well-known/ — a site-content agent surface, not a product API.'
image: https://ossio.io/wp-content/uploads/2023/04/social.png
layout: provider
mcp_servers:
- description: ossio.io mounts a live Model Context Protocol server under the WordPress REST API at /wp-json/mcp/. Two servers are registered — mcp-oauth-server (OAuth-protected, the one named by the RFC 9728 protec
  name: OSSIO Site MCP Server
  slug: ossio-site-mcp-server
modified: '2026-08-26'
name: OSSIO
nav: Providers
network: true
overview: 'OSSIO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Health, Orthopedics, and Life Sciences.


  OSSIO''s developer surface includes support, engineering blog, and 13 more developer resources.'
plans:
- name: OSSIO Plans Pricing
  plan_count: 0
  slug: ossio-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: OSSIO Rate Limits
  slug: ossio-rate-limits
scopes:
- name: OSSIO Scopes
  scope_count: 1
  slug: ossio-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.0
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
screenshot: https://apis.io/screenshots/ossio/ossio-2026-09-02T150904.png
security:
- kind: authentication
  name: OSSIO Authentication
  slug: ossio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OSSIO Domain Security
  slug: ossio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ossio
tags:
- Company
- Medical Devices
- Health
- Orthopedics
- Life Sciences
- Manufacturing
- MCP
- Agents
website: https://ossio.io/
---
