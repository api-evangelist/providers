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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DashLX provides a platform for brands to collect consented customer data; the public documentation lists use‑case guides but no machine‑readable API specification.
  name: DashLX API
  slug: dashlx-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dashlx.com/
- group: design
  href: https://artifacts.apis.io/dashlx/conformance/dashlx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dashlx-conformance.yml
- group: other
  href: https://artifacts.apis.io/dashlx/hosts/dashlx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dashlx-hosts.yml
- group: other
  href: https://artifacts.apis.io/dashlx/vendors/dashlx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dashlx-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.dashlx.com/
- group: auth
  href: https://artifacts.apis.io/dashlx/security/dashlx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dashlx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dashlx/security/dashlx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dashlx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dashlx.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.dashlx.com/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dashlx.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dashlx.com/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dashlx.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.dashlx.com/sign-up
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.dashlx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DashLX provides a platform that helps brands close the lived‑experience gap by enabling customers to opt‑in, share data, and receive personalized experiences. Their solutions span brand executives, product innovators, marketers, ecommerce, retail, fitness, and nutrition sectors, offering tools for data consent, security, and trust. The company emphasizes privacy, SOC‑2 Type II compliance, and a robust trust center, positioning itself as a partner for brands seeking deeper customer intimacy and loyalty.
image: https://cdn.prod.website-files.com/629df583b1cabe0f66a9f0ac/62f52043af7b5bc28427d770_opengraph.webp
layout: provider
modified: '2026-11-30'
name: DashLX
nav: Providers
network: true
overview: 'DashLX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lived Experience, Customer Data, Brand Engagement, Privacy, and Trust Center.


  DashLX''s developer surface includes support, signup flow, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DashLX Domain Security
  slug: dashlx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DashLX Trust Center
  slug: dashlx-trust-center
  summary_line: SOC 2
slug: dashlx
tags:
- Lived Experience
- Customer Data
- Brand Engagement
- Privacy
- Trust Center
website: https://www.dashlx.com
---
