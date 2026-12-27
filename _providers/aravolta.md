---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Per-tenant HTTPS API over the data shown in Aravolta: assets, cabinets, rooms, zones, tenants and their power usage, metrics and time-series readings, alerts, incidents that can be acknowledged and re'
  name: Aravolta REST API
  slug: aravolta-rest-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aravolta/rate-limits/aravolta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aravolta-rate-limits.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.aravolta.com/
- group: auth
  href: https://artifacts.apis.io/aravolta/security/aravolta-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aravolta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aravolta/authentication/aravolta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aravolta-authentication.yml
- group: design
  href: https://artifacts.apis.io/aravolta/conformance/aravolta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aravolta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aravolta/llms/aravolta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aravolta-llms.txt
- group: auth
  href: https://artifacts.apis.io/aravolta/well-known/aravolta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aravolta-security.txt
- group: agent
  href: https://artifacts.apis.io/aravolta/well-known/aravolta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aravolta-well-known.yml
- group: other
  href: https://artifacts.apis.io/aravolta/hosts/aravolta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aravolta-hosts.yml
- group: build
  href: https://artifacts.apis.io/aravolta/integrations/aravolta-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aravolta-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aravolta/vendors/aravolta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aravolta-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.aravolta.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aravolta
- group: auth
  href: https://artifacts.apis.io/aravolta/security/aravolta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aravolta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aravolta/security/aravolta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aravolta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aravolta/security/aravolta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aravolta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aravolta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aravolta.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aravolta.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aravolta.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.aravolta.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aravolta
- group: build
  title: ''
  type: Integrations
  url: https://www.aravolta.com/integrations
- group: company
  title: ''
  type: Partners
  url: https://www.aravolta.com/partners
created: '2026-12-09'
description: Aravolta is a Y Combinator-backed unified data center management platform combining DCIM, BMS, EPMS, branch circuit monitoring, SCADA-style controls, CMMS, NOC tooling, asset management and GPU fleet telemetry in one system. An on-prem collector node speaks SNMP, Redfish, IPMI, Modbus, BACnet, gNMI and NVML, and the platform exposes its assets, cabinets, rooms, tenants, power usage, readings, alerts and incidents over a per-tenant REST API authenticated with an x-api-key header.
image: https://www.aravolta.com/opengraph-image.png?5961f1ed12d12b71
layout: provider
modified: '2026-12-09'
name: Aravolta
nav: Providers
network: true
overview: 'Aravolta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, DCIM, Building Management Systems, and Energy Monitoring.


  Aravolta''s developer surface includes authentication, support, engineering blog, and 21 more developer resources.'
plans:
- name: Aravolta Plans Pricing
  plan_count: 0
  slug: aravolta-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Aravolta Rate Limits
  slug: aravolta-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.66
      facet: regulatory
      mean: 13.2
      score: 30.9
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 26.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aravolta Authentication
  slug: aravolta-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aravolta Domain Security
  slug: aravolta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aravolta Vulnerability Disclosure
  slug: aravolta-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aravolta Trust Center
  slug: aravolta-trust-center
  summary_line: SOC 2, ISO 27001
slug: aravolta
tags:
- Company
- Data Center
- DCIM
- Building Management Systems
- Energy Monitoring
- Infrastructure Monitoring
- GPU
- SCADA
website: https://www.aravolta.com/
---
