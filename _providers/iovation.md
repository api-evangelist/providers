---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.iovation.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.transunion.com/solution/truvalidate — a different registrable domain (iovation.com -> transunion.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Blog
  url: https://www.transunion.com/insights
- group: other
  title: TransUnion
  type: ParentCompany
  url: https://apis.io/providers/transunion/
- group: company
  title: ''
  type: Website
  url: https://www.iovation.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/iovation
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/iovation/deviceprint-SDK-iOS/blob/master/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iovation
- group: build
  href: https://artifacts.apis.io/iovation/packages/iovation-packages.yml
  title: ''
  type: Packages
  url: packages/iovation-packages.yml
- group: build
  href: https://artifacts.apis.io/iovation/packages/iovation-packages.yml
  title: ''
  type: SDKs
  url: packages/iovation-packages.yml
- group: auth
  href: https://artifacts.apis.io/iovation/security/iovation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iovation-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/iovation/llms/iovation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iovation-llms.txt
created: '2026-07-17'
description: iovation is a device-intelligence and online fraud-prevention service acquired by TransUnion in 2018 and now delivered as TransUnion TruValidate Device Risk (the SDK was formerly branded "FraudForce"). It fingerprints web and mobile devices into an encrypted "blackbox," evaluates it against a shared reputation database of billions of devices plus configurable rulesets, and returns a transaction risk assessment. Device data is collected client-side with first-party JavaScript and native iOS/Android SDKs; server-side integration is a SOAP CheckTransactionDetails call over HTTPS. iovation is used for account takeover, new-account fraud, payment fraud, and bot detection.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iovation.png
layout: provider
modified: '2026-10-06'
name: iovation
nav: Providers
network: true
overview: 'iovation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Fraud Prevention, Device Intelligence, and Device Fingerprinting.


  iovation''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.8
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
screenshot: https://apis.io/screenshots/iovation/iovation-2026-07-25T222826.png
security:
- kind: domain-security
  name: iovation Domain Security
  slug: iovation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iovation
tags:
- Company
- Security
- Fraud Prevention
- Device Intelligence
- Device Fingerprinting
- Identity
- Risk Scoring
- Authentication
- TransUnion
website: https://www.iovation.com/
---
