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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SensorUp provides an industrial data platform with APIs for oil and gas data, emissions reporting and compliance solutions.
  name: SensorUp API
  slug: sensorup-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.sensorup.com/security/
- group: agent
  href: https://artifacts.apis.io/sensorup/llms/sensorup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensorup-llms.txt
- group: agent
  href: https://artifacts.apis.io/sensorup/well-known/sensorup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sensorup-well-known.yml
- group: other
  href: https://artifacts.apis.io/sensorup/hosts/sensorup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sensorup-hosts.yml
- group: other
  href: https://artifacts.apis.io/sensorup/vendors/sensorup-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sensorup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sensorup.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://www.sensorup.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensorup.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sensorup.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sensorup.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sensorup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SensorUp
- group: auth
  href: https://artifacts.apis.io/sensorup/security/sensorup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sensorup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sensorup/security/sensorup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensorup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sensorup.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.sensorup.com/mcp
  - status: 403
    url: https://dev.sensorup.com/mcp
  - status: 403
    url: https://developers.sensorup.com/mcp
  - status: 200
    url: https://www.sensorup.com
  reason: partner-login
  state: gated
created: '2026-12-21'
description: SensorUp provides an industrial data platform for oil and gas operators, aggregating sensor data, emissions reporting, and compliance solutions. Their Studio enables workflow automation, while their solutions cover EPA Subpart W, LDAR, CDR credits, corporate GHG, BCER/SWRS, methane, and OGMP 2.0 reporting. The platform integrates with existing IT systems, offering secure, ISO 27001 and SOC 2 Type II certified data handling.
image: https://www.sensorup.com/og-default.png
layout: provider
modified: '2026-12-21'
name: Sensorup
nav: Providers
network: true
overview: 'Sensorup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Oil and Gas and Asset Management.


  Sensorup''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sensorup Domain Security
  slug: sensorup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sensorup Trust Center
  slug: sensorup-trust-center
  summary_line: SOC 2, ISO 27001
slug: sensorup
tags:
- Oil and Gas
- Asset Management
website: https://www.sensorup.com
---
