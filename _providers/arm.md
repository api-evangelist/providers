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
- group: auth
  href: https://artifacts.apis.io/arm/security/arm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arm-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://developer.arm.com/Arm%20Security%20Center
- group: agent
  href: https://artifacts.apis.io/arm/well-known/arm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/arm/well-known/arm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arm-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.arm.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.arm.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.arm.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.arm.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ARM-software
- group: operate
  title: ''
  type: Support
  url: https://community.arm.com
- group: company
  title: ''
  type: Blog
  url: https://www.arm.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arm.com/company/policies/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arm.com/company/policies/privacy
- group: auth
  href: https://artifacts.apis.io/arm/security/arm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arm-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arm/llms/arm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/arm/terms/arm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arm/privacy/arm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arm/eligibility/arm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arm/data-license/arm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arm-data-license.yml
created: '2026-07-17'
description: 'Arm Holdings plc (NASDAQ: ARM) is the semiconductor and software design company behind the energy-efficient Arm architecture that powers the majority of the world''s smartphones and billions of chips across mobile, automotive, IoT, edge AI, servers, and cloud. Arm licenses processor IP (Cortex, Neoverse, Ethos, Mali) and Compute Subsystems rather than manufacturing chips itself. For developers, Arm operates a developer hub, technical documentation, learning paths, community forums, and a large open-source GitHub organization (ARM-software) publishing firmware, compute libraries, and ML tooling. Arm does not currently expose a public REST API product; this profile catalogs its developer surface and web properties.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arm.png
layout: provider
modified: '2026-07-18'
name: Arm
nav: Providers
network: true
overview: 'Arm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Chip Design, Processor IP, and Arm Architecture.


  Arm''s developer surface includes documentation, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arm/arm-2026-07-25T201213.png
security:
- kind: domain-security
  name: Arm Domain Security
  slug: arm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arm Vulnerability Disclosure
  slug: arm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arm
tags:
- Company
- Semiconductors
- Chip Design
- Processor IP
- Arm Architecture
- Embedded
- Edge AI
- Frontier Tech
website: https://www.arm.com
---
