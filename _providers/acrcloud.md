---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: ACRCloud Agentic Access
  operation_count: 21
  slug: acrcloud-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 1
apis:
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Upload and manage audio files and fingerprints within a bucket.
  name: ACRCloud Audio Files API
  slug: acrcloud-audio-files-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Manage broadcast-database monitoring projects and result callbacks.
  name: ACRCloud Broadcast Monitoring API
  slug: acrcloud-broadcast-monitoring-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Manage custom recognition buckets.
  name: ACRCloud Buckets API
  slug: acrcloud-buckets-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Manage file-scanning containers that detect content from buckets.
  name: ACRCloud File Scanning API
  slug: acrcloud-file-scanning-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Recognize music, custom audio, and humming from a sample or fingerprint.
  name: ACRCloud Identification API
  slug: acrcloud-identification-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Look up enriched third-party music metadata.
  name: ACRCloud Metadata API
  slug: acrcloud-metadata-api
artifact_total: 20
collections:
- collection_type: open
  name: ACRCloud Audio Files API
  slug: open-acrcloud-audio-files-api
- collection_type: open
  name: ACRCloud Audio Files Broadcast Monitoring API
  slug: open-acrcloud-broadcast-monitoring-api
- collection_type: open
  name: ACRCloud Audio Files Buckets API
  slug: open-acrcloud-buckets-api
- collection_type: open
  name: ACRCloud Audio Files File Scanning API
  slug: open-acrcloud-file-scanning-api
- collection_type: open
  name: ACRCloud Audio Files Identification API
  slug: open-acrcloud-identification-api
- collection_type: open
  name: ACRCloud Audio Files Metadata API
  slug: open-acrcloud-metadata-api
- collection_type: open
  name: ACRCloud API
  slug: open-acrcloud
common:
- group: agent
  href: https://artifacts.apis.io/acrcloud/agentic-access/acrcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acrcloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acrcloud/security/acrcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acrcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acrcloud/authentication/acrcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acrcloud-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acrcloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acrcloud
- group: company
  title: ''
  type: Website
  url: https://www.acrcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acrcloud.com
- group: commercial
  href: https://artifacts.apis.io/acrcloud/plans/acrcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acrcloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acrcloud/rate-limits/acrcloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acrcloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acrcloud/finops/acrcloud-finops.yml
  title: ''
  type: FinOps
  url: finops/acrcloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://acrcloud.com/blog
created: '2026-06-21'
description: ACRCloud provides automatic content recognition (ACR) APIs for music and audio. The HMAC-signed Identification API recognizes music, custom audio, live channels, and humming from short audio samples or fingerprints, while the bearer-token Console and Metadata APIs manage buckets, file-scanning containers, broadcast-monitoring projects, and rich third-party music metadata.
finops:
- has_sources: true
  method: generated
  name: ACRCloud Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: acrcloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acrcloud.png
layout: provider
modified: '2026-06-21'
name: ACRCloud
nav: Providers
network: true
overview: 'ACRCloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audio Files API, Broadcast Monitoring API, Buckets API, and 3 more. Tagged areas include Audio, Music Recognition, Audio Fingerprinting, Broadcast Monitoring, and Metadata.


  The ACRCloud catalog on APIs.io includes 1 Spectral governance ruleset.


  ACRCloud''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: ACRCloud Plans Pricing
  plan_count: 5
  slug: acrcloud-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: ACRCloud Rate Limits
  slug: acrcloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ACRCloud API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: acrcloud-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.0
    developer_ergonomics: 31.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acrcloud/acrcloud-2026-07-25T181514.png
security:
- kind: authentication
  name: ACRCloud Authentication
  slug: acrcloud-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ACRCloud Domain Security
  slug: acrcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acrcloud
tags:
- Audio
- Music Recognition
- Audio Fingerprinting
- Broadcast Monitoring
- Metadata
- Music
website: https://www.acrcloud.com
---
