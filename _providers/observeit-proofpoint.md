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
  href: https://artifacts.apis.io/observeit-proofpoint/security/observeit-proofpoint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/observeit-proofpoint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/observeit-proofpoint/security/observeit-proofpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observeit-proofpoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proofpoint.com/us/observeit-is-now-proofpoint
- group: auth
  title: ''
  type: Security
  url: https://www.proofpoint.com/us/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proofpoint.com/us/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proofpoint.com/us/legal/license
- group: company
  title: ''
  type: Blog
  url: https://www.proofpoint.com/us/blog
created: '2026-07-17'
description: ObserveIT was an insider threat management (ITM) vendor acquired by Proofpoint in 2019 and folded into the Proofpoint Insider Threat Management product line within Proofpoint's Information Protection portfolio. The platform provides endpoint visibility, user activity monitoring, session timelines, and data-loss detection across careless, malicious, and compromised users, correlating activity across endpoints, email, and cloud. Integration is delivered through webhooks that let SIEM and SOAR tools ingest alerts and automated exports to customer-owned AWS S3 storage; ObserveIT no longer operates as a standalone brand and publishes no public developer portal, OpenAPI specification, or self-service API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/observeit-proofpoint.png
layout: provider
modified: '2026-07-20'
name: ObserveIT (Proofpoint)
nav: Providers
network: true
overview: 'ObserveIT (Proofpoint) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Security, Insider Threat Management, and Data Loss Prevention.


  ObserveIT (Proofpoint)''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/observeit-proofpoint/observeit-proofpoint-2026-08-07T185915.png
security:
- kind: domain-security
  name: ObserveIT (Proofpoint) Domain Security
  slug: observeit-proofpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ObserveIT (Proofpoint) Vulnerability Disclosure
  slug: observeit-proofpoint-vulnerability-disclosure
  summary_line: no policy recorded
slug: observeit-proofpoint
tags:
- Company
- AI Infrastructure
- Security
- Insider Threat Management
- Data Loss Prevention
- Cybersecurity
- Endpoint Monitoring
- Proof Point
website: https://www.proofpoint.com/us/observeit-is-now-proofpoint
---
