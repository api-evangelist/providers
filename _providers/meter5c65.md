---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to the Meter network via GraphQL as documented in the API reference.
  name: Meter API
  slug: meter-api
artifact_total: 8
asyncapis:
- description: ''
  name: Meter5C65 Webhooks
  slug: meter5c65-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/meter5c65/rate-limits/meter5c65-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meter5c65-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meter5c65/plans/meter5c65-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meter5c65-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meter5c65/asyncapi/meter5c65-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/meter5c65-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.meter.com/trust
- group: auth
  href: https://artifacts.apis.io/meter5c65/authentication/meter5c65-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meter5c65-authentication.yml
- group: agent
  href: https://artifacts.apis.io/meter5c65/llms/meter5c65-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meter5c65-llms.txt
- group: auth
  href: https://artifacts.apis.io/meter5c65/well-known/meter5c65-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meter5c65-security.txt
- group: auth
  href: https://artifacts.apis.io/meter5c65/well-known/meter5c65-meter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meter5c65-meter-security.txt
- group: agent
  href: https://artifacts.apis.io/meter5c65/well-known/meter5c65-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meter5c65-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.meter.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meter.com/privacy-statement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meter.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.meter.com/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.meter.com/
- group: company
  title: ''
  type: Blog
  url: https://www.meter.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meter.com/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meter.com/reference/api/siem/aws-console-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meter.com/
- group: auth
  href: https://artifacts.apis.io/meter5c65/security/meter5c65-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meter5c65-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meter5c65/security/meter5c65-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meter5c65-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/meter5c65/hosts/meter5c65-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meter5c65-hosts.yml
- group: other
  href: https://artifacts.apis.io/meter5c65/vendors/meter5c65-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meter5c65-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meter5c65/security/meter5c65-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meter5c65-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meter.com
coverage:
  checked: '2026-12-19'
  detail: Documentation page is a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.meter.com/reference/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Meter provides full‑stack network infrastructure for enterprises, offering hardware such as firewalls, switches, Wi‑Fi 7 access points, 5G cellular gateways and power distribution units, together with software‑led design, deployment, and lifecycle management tools. The company serves companies of all sizes that need enterprise‑grade performance, security and reliability across wired, wireless and cellular networks.
image: https://www.meter.com/assets/og/meter-devices.webp
layout: provider
modified: '2026-12-15'
name: Meter5c65
nav: Providers
network: true
overview: 'Meter5c65 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Network Infrastructure, Enterprise Networking, Hardware, Software, and Wi-Fi.


  The Meter5c65 catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Meter5c65''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Meter5c65 Plans Pricing
  plan_count: 2
  slug: meter5c65-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Meter5c65 Rate Limits
  slug: meter5c65-rate-limits
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 41.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 40.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 76.8
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Meter5c65 Authentication
  slug: meter5c65-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Meter5c65 Domain Security
  slug: meter5c65-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meter5c65 Vulnerability Disclosure
  slug: meter5c65-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Meter5c65 Trust Center
  slug: meter5c65-trust-center
  summary_line: SOC 2, HIPAA
slug: meter5c65
tags:
- Network Infrastructure
- Enterprise Networking
- Hardware
- Software
- Wi-Fi
- Cellular
- Security
website: https://www.meter.com
---
