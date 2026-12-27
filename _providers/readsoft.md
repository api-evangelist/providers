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
- group: company
  title: ''
  type: Blog
  url: https://www.tungstenautomation.com/blog
- group: auth
  href: https://artifacts.apis.io/readsoft/security/readsoft-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/readsoft-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/readsoft/security/readsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readsoft-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/readsoft
- group: company
  title: ''
  type: Website
  url: https://www.tungstenautomation.com/
- group: company
  title: ''
  type: About
  url: https://www.tungstenautomation.com/about
- group: other
  href: https://artifacts.apis.io/readsoft/compliance/readsoft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/readsoft-compliance.yml
created: '2024-01-15'
description: ReadSoft was a provider of intelligent automation and business process management solutions for accounts payable and other document-intensive processes. Acquired by Lexmark in 2014, the technology was rolled into Kofax and is now part of Tungsten Automation. ReadSoft no longer publishes a public developer-facing REST API; its capture and AP automation products are delivered as installed enterprise software with partner-only integration resources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/readsoft.png
layout: provider
modified: '2026-10-06'
name: ReadSoft
nav: Providers
network: true
overview: 'ReadSoft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounts Payable, Business Process Automation, Document Processing, Enterprise Software, and Invoice Processing.


  ReadSoft''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/readsoft/readsoft-2026-06-20T192638.png
security:
- kind: domain-security
  name: ReadSoft Domain Security
  slug: readsoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ReadSoft Trust Center
  slug: readsoft-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: readsoft
tags:
- Accounts Payable
- Business Process Automation
- Document Processing
- Enterprise Software
- Invoice Processing
- OCR
- Capture
website: https://www.tungstenautomation.com/
---
