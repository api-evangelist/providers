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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Observo AI built an AI-native data pipeline platform; documentation is gated behind authentication.
  name: Observo Data Pipelines API
  slug: observo-data-pipelines-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sentinelone.com/
- group: auth
  href: https://artifacts.apis.io/observo/security/observo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/observo-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/observo/llms/observo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observo-llms.txt
- group: auth
  href: https://artifacts.apis.io/observo/well-known/observo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/observo-security.txt
- group: auth
  href: https://artifacts.apis.io/observo/well-known/observo-he-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/observo-he-security.txt
- group: auth
  href: https://artifacts.apis.io/observo/well-known/observo-attivonetworks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/observo-attivonetworks-security.txt
- group: auth
  href: https://artifacts.apis.io/observo/well-known/observo-ar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/observo-ar-security.txt
- group: agent
  href: https://artifacts.apis.io/observo/well-known/observo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/observo-well-known.yml
- group: other
  href: https://artifacts.apis.io/observo/hosts/observo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/observo-hosts.yml
- group: other
  href: https://artifacts.apis.io/observo/vendors/observo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/observo-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sentinelone.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentinelone
- group: auth
  href: https://artifacts.apis.io/observo/security/observo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/observo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/observo/security/observo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/observo-vulnerability-disclosure.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/sentinelone/
- group: auth
  href: https://artifacts.apis.io/observo/security/observo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentinelone.com/platform/data-pipelines/
coverage:
  checked: '2026-12-10'
  detail: Documentation at https://docs.observo.ai requires authentication, preventing access to any public API spec.
  evidence:
  - status: 401
    url: https://docs.observo.ai
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Observo AI built an AI-native data pipeline (telemetry pipeline) platform that optimizes security and observability data in flight, filtering, enriching, and normalizing logs, metrics, and traces into standard schemas like OCSF to cut SIEM and observability data volume and cost before ingestion into the SOC. Founded in 2022 and backed by Felicis, Observo AI was acquired by SentinelOne; the observo.ai domain now 301-redirects to SentinelOne's Singularity AI Data Pipelines product, its documentation host (docs.observo.ai) is authentication-gated, and there is no public developer API, OpenAPI specification, or programmatic surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/observo.png
layout: provider
modified: '2026-07-20'
name: Observo
nav: Providers
network: true
overview: Observo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Pipeline, Observability, Security, and Telemetry.
random_paper: 12
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/observo/observo-2026-08-07T185915.png
security:
- kind: domain-security
  name: Observo Domain Security
  slug: observo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Observo Vulnerability Disclosure
  slug: observo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Observo Trust Center
  slug: observo-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, GDPR
slug: observo
tags:
- Company
- Data Pipeline
- Observability
- Security
- Telemetry
- SIEM
- OCSF
- Artificial Intelligence
- Acquired
website: https://www.sentinelone.com/platform/data-pipelines/
---
