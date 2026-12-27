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
  type: Blog
  url: https://ribboncommunications.com/company/media-center/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ribboncommunications.com/rss/blog
- group: company
  title: ''
  type: Website
  url: https://ribboncommunications.com
- group: operate
  title: ''
  type: Support
  url: https://ribboncommunications.com/services/support-services/ribbon-support-portal
- group: auth
  title: ''
  type: Security
  url: https://ribboncommunications.com/company/company-policies/policies/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/sonus/security/sonus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sonus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sonus/security/sonus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonus-domain-security.yml
created: '2026-07-17'
description: 'Sonus is the API Evangelist network profile for the company that began as Sonus Networks, an early pioneer of VoIP softswitches and session border controllers (SBCs), and which today operates as Ribbon Communications (NASDAQ: RBBN) following its 2017 merger with GENBAND. Ribbon builds real-time communications, IP optical networking, session border control, cloud and edge, and network security and analytics software for service providers and enterprises. This profile originated as a Matrix Partners portfolio lead. Ribbon publishes enterprise product, support, and responsible-disclosure resources but no public developer API or open API specification was found at the time of enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sonus.png
layout: provider
modified: '2026-10-06'
name: Sonus
nav: Providers
network: true
overview: 'Sonus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Communications, Networking, and Telecommunications.


  Sonus'' developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.4
      score: 12.4
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sonus/sonus-2026-09-02T160229.png
security:
- kind: domain-security
  name: Sonus Domain Security
  slug: sonus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sonus Vulnerability Disclosure
  slug: sonus-vulnerability-disclosure
  summary_line: contact published
slug: sonus
tags:
- Company
- Infrastructure
- Communications
- Networking
- Telecommunications
- Session Border Controller
- VoIP
- Security
website: https://ribboncommunications.com
---
