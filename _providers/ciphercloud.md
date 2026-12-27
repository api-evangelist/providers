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
  href: https://artifacts.apis.io/ciphercloud/security/ciphercloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciphercloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://ciphercloud.com
created: '2026-07-17'
description: CipherCloud was a cloud security company, founded in 2010, that pioneered the cloud access security broker (CASB) category. Its platform provided encryption and tokenization, data loss prevention, cloud discovery and shadow IT visibility, threat protection, and compliance controls for SaaS applications such as Salesforce, Office 365, ServiceNow, and Box. Backed by Andreessen Horowitz (a16z) and Index Ventures among others, CipherCloud was acquired by mobile and cloud security vendor Lookout in early 2021, and its CASB technology was folded into Lookout's Secure Cloud Access offering. The standalone ciphercloud.com developer and product surface has since been retired; this profile is retained in the API Evangelist network as a historical company record. No live public API, developer portal, OpenAPI, or documentation surface could be located during enrichment (ciphercloud.com returns HTTP 404 and no developer/docs subdomains resolve).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ciphercloud.png
layout: provider
modified: '2026-07-18'
name: CipherCloud
nav: Providers
network: true
overview: CipherCloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, CASB, and Data Protection.
random_paper: 10
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ciphercloud/ciphercloud-2026-10-11T184250.png
security:
- kind: domain-security
  name: CipherCloud Domain Security
  slug: ciphercloud-domain-security
  summary_line: DMARC
slug: ciphercloud
tags:
- Company
- Security
- Cloud Security
- CASB
- Data Protection
- Encryption
- Compliance
website: http://ciphercloud.com
---
