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
  url: https://www.nauto.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nauto.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.nauto.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nauto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nauto/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nauto.com/legal/website-visitors
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nauto.com/legal/solution-terms
- group: auth
  title: ''
  type: Security
  url: https://www.nauto.com/legal/security-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.nauto.com/legal/security-policy
- group: design
  href: https://artifacts.apis.io/nauto/conformance/nauto-conformance.yml
  title: Compliance posture (SOC 2, ISO 27001)
  type: Conformance
  url: conformance/nauto-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nauto/security/nauto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nauto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nauto/security/nauto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nauto-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nauto/lifecycle/nauto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nauto-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/nauto/compliance/nauto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nauto-compliance.yml
created: '2026-07-17'
description: Nauto is a predictive AI platform for commercial fleet safety. Using in-vehicle AI dash cams and computer vision, it monitors driver behavior in real time, delivers predictive collision alerts before incidents occur, scores driver risk with its VERA system, and powers driver coaching, exoneration, and incident intelligence. Nauto also supports DVIR, IFTA, and ELD fleet-compliance workflows across trucking, delivery, construction, passenger transit, and field-service fleets. Backed by Greylock, Playground Global, and SoftBank Vision Fund, Nauto is SOC 2 Type 1/2 and ISO/IEC 27001:2022 certified.
image: https://cdn.prod.website-files.com/68f2ba22f4fbdfa0c9e2e970/68f2bb29257a10b7e10c16ae_Webclip.png
layout: provider
modified: '2026-07-20'
name: Nauto
nav: Providers
network: true
overview: 'Nauto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Fleet Safety, Fleet Management, and Video Telematics.


  Nauto''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 15.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nauto/nauto-2026-08-07T184713.png
security:
- kind: domain-security
  name: Nauto Domain Security
  slug: nauto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nauto Vulnerability Disclosure
  slug: nauto-vulnerability-disclosure
  summary_line: contact published
slug: nauto
tags:
- Company
- Deep Tech
- Fleet Safety
- Fleet Management
- Video Telematics
- Driver Safety
- Computer Vision
- Artificial Intelligence
- Dash Cam
- Transportation
website: https://www.nauto.com/
---
