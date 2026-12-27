---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.adelphic.com
- group: start
  title: ''
  type: Login
  url: https://dsp.viantinc.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.viantinc.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.viantinc.com/insights/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viantinc.com/privacy-center/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adelphic.com/
- group: design
  href: https://artifacts.apis.io/adelphic-mobile/lifecycle/adelphic-mobile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adelphic-mobile-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.viantinc.com/company/security/
- group: auth
  href: https://artifacts.apis.io/adelphic-mobile/security/adelphic-mobile-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adelphic-mobile-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adelphic-mobile/security/adelphic-mobile-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adelphic-mobile-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.viantinc.com/company/security/
- group: design
  href: https://artifacts.apis.io/adelphic-mobile/conformance/adelphic-mobile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adelphic-mobile-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adelphic-mobile/authentication/adelphic-mobile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adelphic-mobile-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adelphic-mobile/security/adelphic-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adelphic-mobile-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/adelphic-mobile/llms/adelphic-mobile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adelphic-mobile-llms.txt
- group: commercial
  href: https://artifacts.apis.io/adelphic-mobile/plans/adelphic-mobile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adelphic-mobile-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adelphic-mobile/rate-limits/adelphic-mobile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adelphic-mobile-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/adelphic-mobile/packages/adelphic-mobile-packages.yml
  title: ''
  type: Packages
  url: packages/adelphic-mobile-packages.yml
- group: other
  href: https://artifacts.apis.io/adelphic-mobile/privacy/adelphic-mobile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adelphic-mobile-privacy-policy.yml
created: '2026-07-17'
description: 'Adelphic is an enterprise demand-side platform (DSP) for programmatic advertising, originally founded as a mobile-first programmatic buying platform and acquired by Viant Technology in 2017. The Adelphic DSP lets marketers plan, buy, and measure omnichannel campaigns across Connected TV, linear TV, mobile, desktop, streaming audio, and digital out-of-home from a single self-service interface, using Viant''s people-based Household ID identity resolution to activate first- and third-party data and measure outcomes. It is offered as an enterprise SaaS platform with a hosted UI, online knowledge base, and certification/Programmatic University training rather than a public developer API; the adelphic.com domain now operates as a legacy redirect surface pointing to Viant''s product pages. An Adelphic API service does exist and is monitored as its own component on the Adelphic status page, but api.adelphic.com answers every path with HTTP 401 and `WWW-Authenticate: Basic realm="Adelphic"`,
  and the knowledge base is customer-only, so no contract, reference, SDK or pricing is public. Added to the API Evangelist network as a portfolio-company profile surfaced from GV.'
image: https://s42464.pcdn.co/wp-content/uploads/2023/02/cropped-favicon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.viantinc.com over HTTP.
  name: Adelphic Mobile * MCP Server
  slug: adelphic-mobile
modified: '2026-08-12'
name: Adelphic Mobile *
nav: Providers
network: true
overview: 'Adelphic Mobile * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Advertising, AdTech, and Programmatic Advertising.


  Adelphic Mobile *''s developer surface includes support, engineering blog, authentication, and 16 more developer resources.'
plans:
- name: Adelphic Mobile * Plans Pricing
  plan_count: 0
  slug: adelphic-mobile-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Adelphic Mobile * Rate Limits
  slug: adelphic-mobile-rate-limits
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 23.8
  previous_composite: 24.6
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adelphic-mobile/adelphic-mobile-2026-07-25T181622.png
security:
- kind: authentication
  name: Adelphic Mobile * Authentication
  slug: adelphic-mobile-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Adelphic Mobile * Domain Security
  slug: adelphic-mobile-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Adelphic Mobile * Vulnerability Disclosure
  slug: adelphic-mobile-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Adelphic Mobile * Trust Center
  slug: adelphic-mobile-trust-center
  summary_line: SOC 2 Type I
slug: adelphic-mobile
tags:
- Company
- Enterprise
- Advertising
- AdTech
- Programmatic Advertising
- DSP
- Marketing
- Connected TV
website: https://www.adelphic.com
---
