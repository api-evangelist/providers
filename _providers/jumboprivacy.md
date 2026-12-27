---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.jumboprivacy.com/'', ''status'': 303, ''note'': ''declared website redirects to https://blog.withjumbo.com/ — a different registrable domain (jumboprivacy.com -> withjumbo.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.jumboprivacy.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.withjumbo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jumboprivacy
- group: auth
  href: https://artifacts.apis.io/jumboprivacy/security/jumboprivacy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumboprivacy-domain-security.yml
created: '2026-07-17'
description: Jumbo (Jumbo Privacy) was a mobile-first consumer privacy and security assistant founded in 2019 by Pierre Valade, the co-founder of the Sunrise calendar app acquired by Microsoft. The iPhone/Android app helped everyday users take control of their online privacy by automatically hardening privacy settings across services like Google, Facebook, Twitter/X, Amazon, and LinkedIn, cleaning up old social posts, monitoring data breaches, and bundling identity-theft insurance. It was explicitly designed to process user data locally on-device with no server-side processing, so it never exposed a public developer API, SDK, or documented integration surface. Jumbo was backed by investors including Balderton Capital and Thrive Capital before being acqui-hired by cyber-insurer Coalition in 2023; the standalone consumer app was wound down and fully discontinued by 2024. This profile is retained in the API Evangelist network as a historical company record - there is no active API to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jumboprivacy.png
layout: provider
modified: '2026-07-19'
name: Jumbo Privacy
nav: Providers
network: true
overview: 'Jumbo Privacy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Security, Consumer, and Identity Protection.


  Jumbo Privacy''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 27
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
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumboprivacy/jumboprivacy-2026-07-25T223312.png
security:
- kind: domain-security
  name: Jumbo Privacy Domain Security
  slug: jumboprivacy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jumboprivacy
tags:
- Company
- Privacy
- Security
- Consumer
- Identity Protection
- Data Protection
- Mobile App
- Defunct
website: https://www.jumboprivacy.com/
---
