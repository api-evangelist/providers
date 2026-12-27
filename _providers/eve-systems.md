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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/eve-systems/hosts/eve-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eve-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/eve-systems/vendors/eve-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eve-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evehome.com/en/installationsservice/terms
- group: auth
  title: ''
  type: Security
  url: https://www.evehome.com/en/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.evehome.com/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evehome
- group: auth
  href: https://artifacts.apis.io/eve-systems/security/eve-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eve-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evehome.com/
- group: company
  title: ''
  type: Blog
  url: https://www.evehome.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.evehome.com/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evehome.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/eve-systems/terms/eve-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eve-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eve-systems/privacy/eve-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eve-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eve-systems/eligibility/eve-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eve-systems-eligibility.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: failed
    url: https://api.evehome.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Eve Systems designs and manufactures smart home devices that integrate with Apple HomeKit, providing users with intuitive control over heating, lighting, and energy consumption. Their product line includes smart thermostats, radiator valves, smart plugs, and sensors, all managed through the Eve app and supporting Matter standards. The company emphasizes energy efficiency, user-friendly design, and seamless automation across a connected home ecosystem.
image: https://www.evehome.com/sites/default/files/social_media/Open_Graph_Eve.jpg
layout: provider
modified: '2026-10-28'
name: Eve Systems
nav: Providers
network: true
overview: 'Eve Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, Home Kit, IoT, and Energy.


  Eve Systems'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 13.2
      score: 14.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eve-systems/eve-systems-2026-11-03T131652.png
security:
- kind: domain-security
  name: Eve Systems Domain Security
  slug: eve-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eve-systems
tags:
- Company
- Smart Home
- Home Kit
- IoT
- Energy
- Automation
website: https://evehome.com/
---
