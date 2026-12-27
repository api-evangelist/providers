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
  url: https://www.harriscomputer.com/news
- group: auth
  href: https://artifacts.apis.io/harris/security/harris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.harriscomputer.com
- group: other
  title: ''
  type: Portfolio
  url: https://www.harriscomputer.com/our-companies/
- group: company
  title: ''
  type: Careers
  url: https://www.harriscomputer.com/careers/
- group: other
  title: ''
  type: Parent Company
  url: https://www.csisoftware.com
created: '2026-03-24'
description: Harris Computer is a constellation of companies acquiring and operating vertical market software businesses across the public sector, healthcare, utilities, financial services, education, and insurance markets. Harris Computer itself does not publish a unified public developer portal; APIs and integrations are delivered through its individual portfolio companies (such as Harris Local Government, Harris Utilities, Harris Healthcare, and Harris School Solutions). Harris Computer is a subsidiary of Constellation Software Inc.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harris.png
layout: provider
modified: '2026-10-06'
name: Harris Computer
nav: Providers
network: true
overview: 'Harris Computer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Financial Services, Healthcare, Insurance, and Public Sector.


  Harris Computer''s developer surface includes engineering blog and 5 more developer resources.'
press:
- date: ''
  title: Chairman Jordan Seeks Documents About Biden-Harris ...
  url: http://judiciary.house.gov/media/press-releases/chairman-jordan-seeks-documents-about-biden-harris-censorship-pressure
- date: ''
  title: Vice President Harris Announces OMB Policy to Advance ...
  url: https://www.presidency.ucsb.edu/documents/fact-sheet-vice-president-harris-announces-omb-policy-advance-governance-innovation-and
- date: ''
  title: Biden-Harris administration announces groundbreaking AI ...
  url: https://www.dol.gov/newsroom/releases/osec/osec20240516
- date: ''
  title: Biden-Harris Administration Announces Regulatory ...
  url: https://www.bis.gov/press-release/biden-harris-administration-announces-regulatory-framework-responsible-diffusion-advanced-artificial
- date: ''
  title: Biden Administration Actions on AI
  url: https://www.epi.org/database-of-biden-administration-actions-on-ai/
random_paper: 9
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harris/harris-2026-06-20T182519.png
security:
- kind: domain-security
  name: Harris Computer Domain Security
  slug: harris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harris
tags:
- Education
- Financial Services
- Healthcare
- Insurance
- Public Sector
- Utilities
- Vertical Market Software
- Fortune 500
website: https://www.harriscomputer.com
---
