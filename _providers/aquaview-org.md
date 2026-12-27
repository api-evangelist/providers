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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aquaview-org/well-known/aquaview-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aquaview-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/aquaview-org/hosts/aquaview-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aquaview-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/aquaview-org/vendors/aquaview-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aquaview-org-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aquaview.org/
- group: start
  title: ''
  type: Login
  url: https://aquaview.org/login
- group: auth
  href: https://artifacts.apis.io/aquaview-org/security/aquaview-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquaview-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aquaview.org/
- group: docs
  title: ''
  type: Documentation
  url: https://aquaview.org/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api.aquaview.org
- group: company
  title: ''
  type: Blog
  url: https://aquaview.org/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aquaview.org/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aquaview.org/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/aquaview-org/terms/aquaview-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aquaview-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aquaview-org/privacy/aquaview-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aquaview-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aquaview-org/eligibility/aquaview-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aquaview-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aquaview-org/ai-preferences/aquaview-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aquaview-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aquaview-org/data-license/aquaview-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aquaview-org-data-license.yml
created: '2026-11-01'
description: AQUAVIEW provides a multi‑cloud enterprise data platform that unifies data ingestion, cataloging, and secure access across public clouds and on‑premises environments. It offers a STAC‑based catalog, high‑availability services, and APIs for discovering and managing environmental and operational datasets, enabling researchers and enterprises to accelerate product development and data‑driven insights.
image: https://aquaview.org/uploads/mainview-enterprise.jpeg
layout: provider
modified: '2026-11-01'
name: AQUAVIEW
nav: Providers
network: true
overview: 'AQUAVIEW is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Platform, Cloud, Enterprise, Environmental Data, and STAC.


  AQUAVIEW''s developer surface includes documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aquaview-org/aquaview-org-2026-12-08T192702.png
security:
- kind: domain-security
  name: AQUAVIEW Domain Security
  slug: aquaview-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aquaview-org
tags:
- Data Platform
- Cloud
- Enterprise
- Environmental Data
- STAC
website: https://aquaview.org/
---
