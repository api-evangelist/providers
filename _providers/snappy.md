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
api_count: 1
apis:
- description: Snappy's developer API suite for embedding gifting into business systems and workflows, including an embedded gift marketplace and triggered (event-based) gifting.
  name: Snappy API
  slug: snappy-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.snappy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.snappy.com/welcome-to-snappy-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snappy.com/welcome-to-snappy-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.snappy.com/welcome-to-snappy-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snappy.com/pages/quickstart
- group: build
  title: ''
  type: Integrations
  url: https://www.snappy.com/gifting-integrations
- group: operate
  title: ''
  type: Support
  url: https://help.snappy.com
- group: company
  title: ''
  type: Blog
  url: https://www.snappy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.snappy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snappygifts.notion.site/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snappygifts.notion.site/privacynotice
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.snappy.com/
- group: agent
  href: https://artifacts.apis.io/snappy/llms/snappy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snappy-llms.txt
- group: auth
  href: https://artifacts.apis.io/snappy/security/snappy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snappy-domain-security.yml
- group: other
  href: https://artifacts.apis.io/snappy/compliance/snappy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/snappy-compliance.yml
created: '2026-07-17'
description: Snappy is a corporate gifting platform that lets businesses send curated gifts, branded swag, and recipient-choice collections to employees and customers. Beyond its web app, Snappy publishes a developer API suite that embeds gifting into CRMs, HRIS platforms, and marketing-automation tools, triggering gifts from business events such as recognition moments, loyalty milestones, and sales-pipeline events, with budget controls and approval workflows. It also ships Slack and Microsoft Teams integrations. Backed by GGV Capital; sector hr-tech / corporate gifting.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snappy.png
layout: provider
modified: '2026-07-21'
name: Snappy
nav: Providers
network: true
overview: 'Snappy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Corporate Gifting, Employee Recognition, Human Resources, and Rewards.


  Snappy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 18.8
      score: 14.6
      weight: 0.15
    base: 14.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/snappy/snappy-2026-09-02T160006.png
security:
- kind: domain-security
  name: Snappy Domain Security
  slug: snappy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snappy
tags:
- Company
- Corporate Gifting
- Employee Recognition
- Human Resources
- Rewards
- Gifting API
- Employee Engagement
- Swag
website: https://www.snappy.com/
---
