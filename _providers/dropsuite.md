---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://dropsuite.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.dropsuite.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://help.dropsuite.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://help.dropsuite.com/hc/en-us/articles/20422080552855-15-API-Settings
- group: company
  title: ''
  type: Blog
  url: https://dropsuite.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dropsuite.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dropsuite.com/terms/
- group: auth
  href: https://artifacts.apis.io/dropsuite/authentication/dropsuite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dropsuite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dropsuite/security/dropsuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropsuite-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dropsuite/llms/dropsuite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropsuite-llms.txt
created: '2026-07-17'
description: Dropsuite, now a NinjaOne company, is a cloud backup, archiving, and recovery platform built for managed service providers (MSPs) and their small-to-midsize business customers. It provides automated backup and one-click restore for Microsoft 365, Microsoft Entra ID, Google Workspace, email, and website/database data, plus long-term email archiving with legal hold, eDiscovery, and journaling for compliance. Partners manage tenants through a multi-tenant portal and can automate provisioning, reporting, and reconciliation through a partner REST API gated to Direct Partners and Distributors (credentials issued in the Partner Portal under Settings -> API Settings). Dropsuite was surfaced as a portfolio company of 500 Global and profiled in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dropsuite.png
layout: provider
modified: '2026-07-18'
name: Dropsuite
nav: Providers
network: true
overview: 'Dropsuite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Backup, Data Protection, Email Archiving, and Microsoft 365.


  Dropsuite''s developer surface includes documentation, support, API reference, engineering blog, authentication, and 5 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dropsuite/dropsuite-2026-07-25T212426.png
security:
- kind: authentication
  name: Dropsuite Authentication
  slug: dropsuite-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Dropsuite Domain Security
  slug: dropsuite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dropsuite
tags:
- Company
- Cloud Backup
- Data Protection
- Email Archiving
- Microsoft 365
- Google Workspace
- MSP
- Compliance
- eDiscovery
- Disaster Recovery
website: https://dropsuite.com
---
