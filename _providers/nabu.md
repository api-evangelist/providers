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
  href: https://artifacts.apis.io/nabu/security/nabu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nabu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nabu/llms/nabu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nabu-llms.txt
- group: company
  title: ''
  type: Website
  url: https://nabu.io/
- group: company
  title: ''
  type: Blog
  url: https://www.nabu.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nabu.io/
- group: operate
  title: ''
  type: Support
  url: https://www.nabu.io/contact
- group: start
  title: ''
  type: Login
  url: https://app.nabu.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nabu-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nabu.io/politique-de-confidentialite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nabu-io
- group: other
  href: https://artifacts.apis.io/nabu/privacy/nabu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nabu-privacy-policy.yml
created: '2026-07-17'
description: Nabu is an AI-powered customs clearance platform that automates international trade compliance end to end. It collects shipment data from emails, PDFs, Excel files, databases, and TMS records via API, EDI, SFTP, or email, prepares complete compliant customs files, and generates pre-filled import/export declarations ready for submission in standard customs software. Nabu targets customs brokers and declaration teams, offering autonomous processing, workload flexibility to absorb staffing gaps, and full auditability across multiple regions and local regulatory regimes. Backed by Techstars. No public developer API, documentation, or SDKs are published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nabu.png
layout: provider
modified: '2026-07-20'
name: Nabu
nav: Providers
network: true
overview: 'Nabu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customs, Trade Compliance, Logistics, and Supply Chain.


  Nabu''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 10.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nabu/nabu-2026-08-07T184600.png
security:
- kind: domain-security
  name: Nabu Domain Security
  slug: nabu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nabu
tags:
- Company
- Customs
- Trade Compliance
- Logistics
- Supply Chain
- International Trade
- Automation
- Artificial Intelligence
website: https://nabu.io/
---
