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
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/rambus/security/rambus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rambus-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/rambus/conformance/rambus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rambus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rambus/llms/rambus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rambus-llms.txt
- group: agent
  href: https://artifacts.apis.io/rambus/well-known/rambus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rambus-well-known.yml
- group: other
  href: https://artifacts.apis.io/rambus/hosts/rambus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rambus-hosts.yml
- group: other
  href: https://artifacts.apis.io/rambus/vendors/rambus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rambus-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rambus.com/security/response-center/
- group: company
  title: ''
  type: Website
  url: https://www.rambus.com/
- group: auth
  href: https://artifacts.apis.io/rambus/security/rambus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rambus-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rambus.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.rambus.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.rambus.com/leadership/
- group: operate
  title: ''
  type: Support
  url: https://support.rambus.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rambus.com/privacy-policy/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.rambus.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rambus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/rambusweb
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rambus.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Rambus sells memory interface chips and licensed silicon IP through sales engagements; rambus.com is a WordPress marketing site whose only machine-readable surfaces are the CMS's own REST index and an OAuth-gated WordPress MCP plugin endpoint (401), the support center is a Salesforce customer login, and no developer docs, API reference or contract is published.
  evidence:
  - status: 200
    url: https://www.rambus.com/
  - status: 200
    url: https://www.rambus.com/llms.txt
  - status: 401
    url: https://www.rambus.com/wp-json/mcp/mcp-oauth-server
  - status: 200
    url: https://support.rambus.com/s/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rambus is a semiconductor company headquartered in San Jose, California that creates memory interface chips (DDR5 DIMM chipsets, server PMICs) and silicon IP for interface, memory controller and hardware security (CryptoManager Root of Trust, crypto accelerator cores, protocol engines, MatrixSSL and IPsec toolkits) for data center, AI, automotive and IoT customers. It sells through licensing and sales engagements and does not publish a public developer API; its security response center publishes advisories and a PSIRT vulnerability reporting process.
image: https://www.rambus.com/wp-content/uploads/2020/10/Rambus_homepage.png
layout: provider
modified: '2026-12-23'
name: Rambus
nav: Providers
network: true
overview: 'Rambus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Silicon IP, Memory, and Hardware Security.


  Rambus'' developer surface includes engineering blog, support, YouTube channel, and 15 more developer resources.'
plans:
- name: Rambus Plans Pricing
  plan_count: 0
  slug: rambus-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Rambus Rate Limits
  slug: rambus-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rambus Domain Security
  slug: rambus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rambus Vulnerability Disclosure
  slug: rambus-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rambus
tags:
- Company
- Semiconductors
- Silicon IP
- Memory
- Hardware Security
- Data Center
website: https://www.rambus.com/
---
