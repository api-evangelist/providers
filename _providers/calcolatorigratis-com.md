---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server for Italian IMU property tax: looks up a municipality''s 2026 base IMU rates with the resolution and the official Finance Department link, and calculates IMU 2026 for '
  name: Calcolatori Gratis IMU MCP Server
  slug: imu-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/calcolatorigratis-com/plans/calcolatorigratis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calcolatorigratis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/calcolatorigratis-com/components/calcolatorigratis-com-components.yml
  title: ''
  type: Components
  url: components/calcolatorigratis-com-components.yml
- group: design
  href: https://artifacts.apis.io/calcolatorigratis-com/conventions/calcolatorigratis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calcolatorigratis-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/calcolatorigratis-com/security/calcolatorigratis-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/calcolatorigratis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calcolatorigratis-com/authentication/calcolatorigratis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calcolatorigratis-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/calcolatorigratis-com/llms/calcolatorigratis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calcolatorigratis-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/calcolatorigratis-com/well-known/calcolatorigratis-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/calcolatorigratis-com-security.txt
- group: agent
  href: https://artifacts.apis.io/calcolatorigratis-com/well-known/calcolatorigratis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calcolatorigratis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/calcolatorigratis-com/hosts/calcolatorigratis-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/calcolatorigratis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/calcolatorigratis-com/vendors/calcolatorigratis-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/calcolatorigratis-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/calcolatorigratis-com/security/calcolatorigratis-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/calcolatorigratis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calcolatorigratis-com/security/calcolatorigratis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calcolatorigratis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calcolatorigratis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://calcolatorigratis.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://calcolatorigratis.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calcolatorigratis.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calcolatorigratis.com/termini-di-servizio/
- group: operate
  title: ''
  type: Support
  url: https://calcolatorigratis.com/contatti/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://calcolatorigratis.com/privacy-policy/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://calcolatorigratis.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Calcolatori Gratis (calcolatorigratis.com) is an Italian portal of free online calculators for finance, tax, health, maths and everyday life, run by Raffaele Nocera since 2025 and funded by advertising. Calculations run in the browser, each tool shows its formula and legal or scientific reference, and selected calculators can be embedded on other sites as iframes. It also operates a keyless remote MCP server, listed in the MCP Registry as com.calcolatorigratis/imu, that returns the 2026 IMU (Italian municipal property tax) rates of any comune and computes the tax due, the 2026 balance and the June 2027 instalment.
image: https://calcolatorigratis.com/wp-content/themes/calc3-opus-geminicliV5/assets/images/og-default.png?v=20260622
layout: provider
mcp_servers:
- description: Remote MCP server at imu.calcolatorigratis.com over streamable HTTP; 2 tools listed.
  name: Calcolatori Gratis MCP Server
  slug: com-calcolatorigratis-imu
modified: '2026-12-24'
name: Calcolatori Gratis
nav: Providers
network: true
overview: 'Calcolatori Gratis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calculators, Tax, Italy, and Property Tax.


  Calcolatori Gratis'' developer surface includes authentication, documentation, engineering blog, support, and 15 more developer resources.'
plans:
- name: Calcolatori Gratis Plans Pricing
  plan_count: 1
  slug: calcolatorigratis-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Calcolatori Gratis Rate Limits
  slug: calcolatorigratis-com-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Calcolatori Gratis Authentication
  slug: calcolatorigratis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Calcolatori Gratis Domain Security
  slug: calcolatorigratis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Calcolatori Gratis Vulnerability Disclosure
  slug: calcolatorigratis-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: calcolatorigratis-com
tags:
- Company
- Calculators
- Tax
- Italy
- Property Tax
- MCP
- Finance
website: https://calcolatorigratis.com/
---
