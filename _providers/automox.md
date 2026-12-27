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
- description: REST API for managing the Automox endpoint management platform including organizations, zones, devices, groups, policies, packages, worklets, commands, events, reports, and user accounts. Authenticati
  name: Automox API
  slug: api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.automox.com/blog
- group: auth
  href: https://artifacts.apis.io/automox/security/automox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/automox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/automox/security/automox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/automox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/automox/security/automox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/automox-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/automox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/automox
- group: company
  title: ''
  type: Website
  url: https://www.automox.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.automox.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.automox.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://console.automox.com/signup
- group: other
  href: https://artifacts.apis.io/automox/compliance/automox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/automox-compliance.yml
created: '2026-05-11'
description: Automox is a cloud-native IT operations and endpoint management platform that automates patching, configuration, and software deployment across Windows, macOS, and Linux devices from a single console. The Automox API is a REST API that gives developers programmatic access to organizations, zones, devices, groups, policies, packages, worklets, commands, events, reports, and users for building integrations and automating endpoint management workflows, authenticated with API keys.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/automox.png
layout: provider
modified: '2026-10-06'
name: Automox
nav: Providers
network: true
overview: 'Automox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Endpoint Management, Patch Management, IT Operations, Device Management, and Configuration Management.


  Automox''s developer surface includes engineering blog, documentation, pricing, signup flow, and 7 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/automox/automox-2026-06-20T172659.png
security:
- kind: domain-security
  name: Automox Domain Security
  slug: automox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Automox Vulnerability Disclosure
  slug: automox-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Automox Trust Center
  slug: automox-trust-center
  summary_line: SOC 2, PCI DSS, GDPR, CSA STAR
slug: automox
tags:
- Endpoint Management
- Patch Management
- IT Operations
- Device Management
- Configuration Management
- Security
website: https://www.automox.com
---
