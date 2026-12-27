---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://upthere.com'', ''status'': 302, ''note'': ''declared website redirects to https://support-en.wd.com:443/app/error/error_id/1/session/L2F2LzEvdGltZS8xNzg4NDU0MjE2L2dlbi8xNzg4NDU0MjE2L3NpZC9mVXJZbThDTDlObEpRS0VlT2pQQ1hnZnE5ZHFIb2NkSDVlTENkJTdFJTdFOWxkYnVUdWk2c1pSNWZtWUcwNUwxNjdNQ0hOZlA0a0RNMF94aXUwcVhQUHBPM0toV3Jrdzd1U0xxR3ZTbV93WmVEX3hIRjhiVDBrMnVxaFVRJTIxJTIx — a different registrable domain (upthere.com -> wd.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://upthere.com
- group: auth
  href: https://artifacts.apis.io/upthere/security/upthere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upthere-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/upthere/well-known/upthere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upthere-well-known.yml
- group: agent
  href: https://artifacts.apis.io/upthere/llms/upthere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upthere-llms.txt
created: '2026-07-17'
description: Upthere was a consumer cloud-storage company backed by GV and founded by former Apple software engineering chief Bertrand Serlet. Its Upthere Home app was designed as "one home" for photos, videos, music, and documents, stored directly in the Upthere cloud with fast search, private sharing, and shared "Loops". Western Digital acquired Upthere in 2017 and later discontinued the service; upthere.com now 302-redirects every path to a retired Western Digital support notice. Upthere never published a public developer API, and no API surface remains — this profile records the company identity and the posture of the surviving domain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upthere.png
layout: provider
modified: '2026-07-21'
name: Upthere
nav: Providers
network: true
overview: Upthere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cloud Storage, File Sharing, and Photos.
random_paper: 5
score:
  band: minimal
  composite: 0.0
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upthere/upthere-2026-09-02T165134.png
security:
- kind: domain-security
  name: Upthere Domain Security
  slug: upthere-domain-security
  summary_line: TLSv1.3 · HSTS
slug: upthere
tags:
- Company
- Consumer
- Cloud Storage
- File Sharing
- Photos
- Media
- Defunct
- Acquired
website: https://upthere.com
---
