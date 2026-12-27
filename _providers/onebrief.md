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
- group: company
  title: ''
  type: Website
  url: https://www.onebrief.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.onebrief.com/platform/features
- group: operate
  title: ''
  type: Support
  url: https://www.onebrief.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.onebrief.com/media-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Onebrief
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onebrief.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onebrief.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/onebrief/security/onebrief-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onebrief-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/onebrief/terms/onebrief-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onebrief-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onebrief/privacy/onebrief-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onebrief-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onebrief/eligibility/onebrief-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onebrief-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onebrief/data-license/onebrief-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onebrief-data-license.yml
created: '2026-07-17'
description: Onebrief is a defense-technology company building a unified command workspace for military planning, decision-making, and staff collaboration. The web-based platform centralizes live, synchronized operational data into reusable "Cards" that produce C2 charts, maps, timelines, presentations, documents, and whiteboards from live data rather than static content, with doctrine-aware AI assistance (built on Anthropic Claude) that anticipates dependencies and surfaces critical information early. In August 2024 Onebrief launched a policy-aware, versioned API that accepts data in common DoD formats and connects key mission systems such as Maven Smart System and Advana into a live, shared mission picture, supporting bidirectional data flow across classified and unclassified networks (SIPR, NIPR, JWICS) in alignment with JADC2 data interoperability goals. Backed by Battery Ventures, General Catalyst, Insight Partners, and Sapphire Ventures. The API is a government-deployed product with
  no public developer portal, specification, or self-serve base URL.
image: https://cdn.prod.website-files.com/6683e954c07d4cb25e84cd8d/669c05a460c710804a385753_OG.jpg
layout: provider
modified: '2026-07-20'
name: Onebrief
nav: Providers
network: true
overview: 'Onebrief is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Military, Command and Control, and Decision Intelligence.


  Onebrief''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onebrief/onebrief-2026-08-07T190301.png
security:
- kind: domain-security
  name: Onebrief Domain Security
  slug: onebrief-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onebrief
tags:
- Company
- Defense
- Military
- Command and Control
- Decision Intelligence
- Planning
- Collaboration
- Data Interoperability
- JADC2
- Artificial Intelligence
website: https://www.onebrief.com/
---
