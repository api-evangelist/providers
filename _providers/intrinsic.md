---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://withintrinsic.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.variance.com/ — a different registrable domain (withintrinsic.com -> variance.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 1
apis:
- description: Unified Trust & Safety API exposing ML classifiers, enrichments, account graph lineage, and real-time rule evaluation for anti-abuse workflows. Access is gated behind an issued API key; developer docu
  name: Intrinsic API
  slug: intrinsic-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.variance.com/press
- group: company
  title: ''
  type: Website
  url: https://withintrinsic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.intrinsicapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intrinsicapi.com/
- group: auth
  href: https://artifacts.apis.io/intrinsic/well-known/intrinsic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intrinsic-security.txt
- group: agent
  href: https://artifacts.apis.io/intrinsic/well-known/intrinsic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intrinsic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/intrinsic/security/intrinsic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intrinsic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intrinsic/security/intrinsic-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/intrinsic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intrinsic/security/intrinsic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intrinsic-domain-security.yml
created: '2026-07-17'
description: Intrinsic is a unified Trust & Safety platform that gives safety teams a single API and dashboard to detect, investigate, and enforce against abuse across user- and AI-generated content, fraud, and marketplace abuse. The platform surfaces machine-learning classifiers (for example text toxicity and IP trust scoring), account graph lineage for linkage analysis, geo enrichers, and global intelligence signals through a synchronous API, and lets teams author, version, deploy, and monitor real-time anti-abuse rules from a hosted dashboard. Founded in 2022 in San Francisco by Karine Mellata and Michael Lin (previously on Trust & Safety ML and data-engineering infrastructure at Apple and Discord), Intrinsic has since rebranded to Variance (variance.co); the Intrinsic-branded developer surfaces at docs.intrinsicapi.com and api.intrinsicapi.com remain in service.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intrinsic.png
layout: provider
modified: '2026-10-06'
name: Intrinsic
nav: Providers
network: true
overview: 'Intrinsic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust and Safety, Content Moderation, Anti-Abuse, and Fraud Prevention.


  Intrinsic''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 8.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.75
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intrinsic/intrinsic-2026-07-25T222730.png
security:
- kind: domain-security
  name: Intrinsic Domain Security
  slug: intrinsic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Intrinsic Vulnerability Disclosure
  slug: intrinsic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: intrinsic
tags:
- Company
- Trust and Safety
- Content Moderation
- Anti-Abuse
- Fraud Prevention
- Machine Learning
- Risk Intelligence
website: https://withintrinsic.com
---
