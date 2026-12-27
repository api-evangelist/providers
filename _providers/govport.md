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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.govport.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.govport.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govport.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/govport
- group: auth
  href: https://artifacts.apis.io/govport/security/govport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govport-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/govport/terms/govport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/govport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/govport/eligibility/govport-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/govport-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/govport/ai-preferences/govport-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/govport-ai-preferences.yml
created: '2026-07-17'
description: GovPort is a Software-as-a-Service platform built specifically for government contractors (GovCons) to manage subcontractor performance, compliance, and collaboration. It centralizes critical contract records, sends primes and subs automated requirements to keep every party compliant, and lets GovCons securely share and manage deliverables with one another across teams. Positioned as subcontractor management software for the federal contracting ecosystem, GovPort emphasizes high levels of data privacy and security. It was surfaced as a portfolio company of QED Investors and added to the API Evangelist network; the company references APIs in its terms of service but does not publish a public developer portal, API reference, or machine-readable specification at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/govport.png
layout: provider
modified: '2026-10-06'
name: Govport
nav: Providers
network: true
overview: 'Govport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government Contracting, GovCon, Compliance, and Subcontractor Management.


  Govport''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.3
      score: 4.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govport/govport-2026-07-25T220141.png
security:
- kind: domain-security
  name: Govport Domain Security
  slug: govport-domain-security
  summary_line: TLSv1.3 · DMARC
slug: govport
tags:
- Company
- Government Contracting
- GovCon
- Compliance
- Subcontractor Management
- Software-as-a-Service
- GovTech
website: https://www.govport.com
---
