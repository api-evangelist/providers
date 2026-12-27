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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/acalvio/security/acalvio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acalvio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acalvio.com
- group: company
  title: ''
  type: Blog
  url: https://www.acalvio.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acalvio.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/acalvio/privacy/acalvio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acalvio-privacy-policy.yml
created: '2026-07-17'
description: Acalvio Technologies is a cybersecurity company specializing in cyber deception technology for preemptive defense. Its platform detects, disrupts, and defeats advanced threats, ransomware, and identity-based attacks by deploying autonomous, AI-driven deception across enterprise, cloud, and government environments. Acalvio integrates with existing security infrastructure such as CrowdStrike Falcon Identity Protection, Splunk, Microsoft Sentinel, and other SIEM/SOAR solutions, and partners with AWS, Microsoft, and Google Cloud. Acalvio does not currently publish a public developer API, developer portal, or SDK; this profile captures its public web and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acalvio.png
layout: provider
modified: '2026-07-17'
name: Acalvio
nav: Providers
network: true
overview: 'Acalvio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cybersecurity, Deception Technology, and Threat Detection.


  Acalvio''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acalvio/acalvio-2026-07-25T181422.png
security:
- kind: domain-security
  name: Acalvio Domain Security
  slug: acalvio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acalvio
tags:
- Company
- Artificial Intelligence
- Cybersecurity
- Deception Technology
- Threat Detection
- Identity Protection
- Cloud Security
- Ransomware
website: https://www.acalvio.com
---
