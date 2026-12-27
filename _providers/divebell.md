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
  href: https://artifacts.apis.io/divebell/security/divebell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divebell-domain-security.yml
- group: company
  title: Divebell Website
  type: Website
  url: https://www.divebell.com
- group: company
  title: Divebell Blog
  type: Blog
  url: https://www.divebell.com/blog
- group: operate
  title: Exterro Data Discovery Status (Divebell)
  type: StatusPage
  url: https://status.divebell.com
- group: start
  title: Divebell Application Login
  type: Login
  url: https://app.divebell.com
- group: agent
  href: https://artifacts.apis.io/divebell/llms/divebell-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/divebell-llms.txt
created: '2026-07-17'
description: 'Divebell is a cloud-native data privacy and security compliance platform that helps organizations discover, classify, and protect sensitive data and personally identifiable information (PII) across their data sources. The platform pairs continuous, intelligent data scanning with "Deep Automation" to deliver four capability areas: Data Discovery (data classification, data mapping, and access management), Compliance Automation (risk assessment, data retention, and regulatory compliance), DSR Fulfillment (data subject request workflows, subject mapping, and automated retrieval), and Risk Protection (a policy engine, "Risk Sonar," and remediation actions). Delivered as a lightweight modern SaaS with private data processing, Divebell protects customer data across sources such as Snowflake and AWS. Divebell was surfaced as a portfolio company of Uncork Capital and is now part of the Exterro family, operating as Exterro Data Discovery.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/divebell.png
layout: provider
modified: '2026-07-18'
name: Divebell
nav: Providers
network: true
overview: 'Divebell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Data Discovery, Data Classification, and PII.


  Divebell''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 9.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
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
    developer_ergonomics: 1.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 7.9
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
screenshot: https://apis.io/screenshots/divebell/divebell-2026-10-11T184314.png
security:
- kind: domain-security
  name: Divebell Domain Security
  slug: divebell-domain-security
  summary_line: DMARC
slug: divebell
tags:
- Company
- Privacy
- Data Discovery
- Data Classification
- PII
- Compliance
- DSAR
- Risk Management
- Data Security
- Data Governance
website: https://www.divebell.com
---
