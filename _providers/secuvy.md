---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-driven data security and privacy platform delivering data discovery, classification, DSPM, privacy automation, and AI governance through more than 250 connectors. The platform offers an open API fr
  name: Secuvy Platform
  slug: secuvy-platform
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/secuvy/plans/secuvy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secuvy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/secuvy/rate-limits/secuvy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secuvy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/secuvy/finops/secuvy-finops.yml
  title: ''
  type: FinOps
  url: finops/secuvy-finops.yml
- group: auth
  href: https://artifacts.apis.io/secuvy/security/secuvy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secuvy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secuvy.ai/
- group: other
  title: ''
  type: Overview
  url: https://secuvy.ai/overview/
- group: other
  title: ''
  type: AWSMarketplace
  url: https://aws.amazon.com/marketplace/seller-profile?id=edd93f3e-2b2a-43e2-89d2-f8a8eae3e392
- group: company
  title: ''
  type: Blog
  url: https://secuvy.ai/feed/
created: '2026-05-23'
description: Secuvy is an AI data filtering and data security platform that combines data discovery, classification, data security posture management, privacy automation, and AI governance into a single product. The platform automates detection and classification of sensitive data across hybrid and multi-cloud environments and prevents regulated data from leaking into AI tools, assistants, and inference pipelines. Secuvy offers more than 250 connectors covering AWS, Azure, GCP, Microsoft 365, Salesforce, Slack, Jira, ServiceNow, Snowflake, Databricks, BigQuery, MongoDB, and on-premise systems like Windows File Servers, SharePoint, and NFS. Authentication options include OAuth, SAML, and API key based integration, and developers can build custom connectors against any system with a public API. Public API reference documentation was not located during research; technical detail is provided through Secuvy's sales and onboarding teams.
finops:
- has_sources: false
  method: generated
  name: Secuvy Finops
  primary_unit: ''
  service_category: API
  slug: secuvy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/secuvy.png
layout: provider
modified: '2026-05-23'
name: Secuvy
nav: Providers
network: true
overview: 'Secuvy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Secuvy, Data Security, Privacy, PII Discovery, and DSPM.


  Secuvy''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Secuvy Plans Pricing
  plan_count: 1
  slug: secuvy-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Secuvy Rate Limits
  slug: secuvy-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 7.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secuvy/secuvy-2026-06-20T193629.png
security:
- kind: domain-security
  name: Secuvy Domain Security
  slug: secuvy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: secuvy
tags:
- Secuvy
- Data Security
- Privacy
- PII Discovery
- DSPM
- AI Governance
- Classification
- Connectors
- Compliance
- Data Discovery
website: https://secuvy.ai/
---
