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
- group: auth
  href: https://artifacts.apis.io/arcsight/security/arcsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opentext.com/products/arcsight-enterprise-security-manager
- group: docs
  title: ''
  type: Documentation
  url: https://www.microfocus.com/documentation/arcsight/
- group: operate
  title: ''
  type: Support
  url: https://community.opentext.com/cyberres/arcsight/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.opentext.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentext
- group: company
  title: ''
  type: Website
  url: https://www.opentext.com/
created: '2026-07-17'
description: ArcSight is an enterprise security information and event management (SIEM) platform, now part of OpenText Cybersecurity (formerly Micro Focus, and HP before that). The ArcSight family centers on Enterprise Security Manager (ESM) for real-time correlation and threat detection, alongside Logger for log management and compliance, SmartConnectors for data collection and normalization, Intelligence for behavioral analytics, and Recon for search and investigation. ArcSight was an early Kleiner Perkins portfolio company. It exposes REST and web-services APIs (ESM client services, Logger Web Services, and SCIM user provisioning) primarily to on-premises and SaaS customer deployments rather than as a public developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcsight.png
layout: provider
modified: '2026-07-18'
name: ArcSight
nav: Providers
network: true
overview: 'ArcSight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, SIEM, Cybersecurity, and Threat Detection.


  ArcSight''s developer surface includes documentation, support, and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.25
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcsight/arcsight-2026-07-25T201054.png
security:
- kind: domain-security
  name: ArcSight Domain Security
  slug: arcsight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arcsight
tags:
- Company
- Security
- SIEM
- Cybersecurity
- Threat Detection
- Log Management
- Compliance
- Enterprise Security
- Analytics
website: https://www.opentext.com/products/arcsight-enterprise-security-manager
---
