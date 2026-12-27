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
- description: Developer API documentation for Screening Eagle, providing access to sensor data and AI services.
  name: Screening Eagle API
  slug: screening-eagle-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.screeningeagle.com/en/legal/website-data-privacy-policy
- group: agent
  href: https://artifacts.apis.io/screening-eagle/llms/screening-eagle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screening-eagle-llms.txt
- group: auth
  href: https://artifacts.apis.io/screening-eagle/well-known/screening-eagle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/screening-eagle-security.txt
- group: auth
  href: https://artifacts.apis.io/screening-eagle/well-known/screening-eagle-es-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/screening-eagle-es-security.txt
- group: agent
  href: https://artifacts.apis.io/screening-eagle/well-known/screening-eagle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screening-eagle-well-known.yml
- group: other
  href: https://artifacts.apis.io/screening-eagle/hosts/screening-eagle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/screening-eagle-hosts.yml
- group: other
  href: https://artifacts.apis.io/screening-eagle/vendors/screening-eagle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/screening-eagle-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.screeningeagle.com/en/about-us/news
- group: start
  title: ''
  type: Login
  url: https://www.screeningeagle.com/partner/signin
- group: other
  title: ''
  type: Leadership
  url: https://www.screeningeagle.com/en/company/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/screeningeagle
- group: auth
  href: https://artifacts.apis.io/screening-eagle/security/screening-eagle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/screening-eagle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/screening-eagle/security/screening-eagle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screening-eagle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.screeningeagle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs-io.screeningeagle.com/
- group: other
  title: ''
  type: DeveloperAPI
  url: https://docs-io.screeningeagle.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs-io.screeningeagle.com/
coverage:
  checked: '2026-12-21'
  detail: Docs are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec was found despite probing known locations.
  evidence:
  - status: 404
    url: https://docs-io.screeningeagle.com/openapi.json
  - status: 404
    url: https://api.screeningeagle.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Screening Eagle Technologies brings intelligence to the built world, offering sensor‑based solutions and AI‑driven software for asset owners, engineers, contractors and specialists. Its Eagle IQ platform and Eagle Sense products provide live field visualization, data capture, and a living record of structures, powered by Eagle Intelligence. Headquartered in Zurich and Singapore, the company serves over 100 countries with calibration labs, service centers, and a developer API for integration.
image: https://media.screeningeagle.com/asset/main/set-home-thumbnail2@2x.jpg
layout: provider
modified: '2026-12-21'
name: Screening Eagle Technologies
nav: Providers
network: true
overview: 'Screening Eagle Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sensors, Artificial Intelligence, Construction, and Asset Management.


  Screening Eagle Technologies'' developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Screening Eagle Technologies Domain Security
  slug: screening-eagle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Screening Eagle Technologies Vulnerability Disclosure
  slug: screening-eagle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: screening-eagle
tags:
- Company
- Sensors
- Artificial Intelligence
- Construction
- Asset Management
website: https://www.screeningeagle.com/
---
