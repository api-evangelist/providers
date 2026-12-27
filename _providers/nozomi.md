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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.nozominetworks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://technicaldocs.nozominetworks.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nozominetworks.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nozominetworks
- group: auth
  href: https://artifacts.apis.io/nozomi/security/nozomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nozomi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nozomi/security/nozomi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nozomi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.nozominetworks.com/
- group: agent
  href: https://artifacts.apis.io/nozomi/llms/nozomi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nozomi-llms.txt
created: '2026-07-17'
description: Nozomi Networks is an operational technology (OT), IoT and cyber-physical systems security company providing asset visibility, vulnerability management and threat detection for industrial and critical infrastructure environments. Its platform pairs the Vantage cloud console and the on-premises Central Management Console (CMC) with the Guardian, Guardian Air (wireless) and Arc (endpoint) sensors, plus Threat Intelligence and Asset Intelligence modules, monitoring OT/IoT/IT devices across thousands of deployments in energy, manufacturing, healthcare, transportation, water, mining, maritime, retail and government sectors. A Vantage REST API and an N2OS / Universal SDK support programmatic integration; the full API reference is delivered inside the authenticated Vantage tenant and technical documentation portal rather than as a public OpenAPI description.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nozomi.png
layout: provider
modified: '2026-07-20'
name: Nozomi
nav: Providers
network: true
overview: 'Nozomi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, OT Security, IoT Security, and Industrial Control Systems.


  Nozomi''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nozomi/nozomi-2026-08-07T185649.png
security:
- kind: domain-security
  name: Nozomi Domain Security
  slug: nozomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nozomi Vulnerability Disclosure
  slug: nozomi-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: nozomi
tags:
- Company
- Security
- OT Security
- IoT Security
- Industrial Control Systems
- Cybersecurity
- Critical Infrastructure
- Threat Detection
- Asset Visibility
- Operational Technology
website: https://www.nozominetworks.com/
---
