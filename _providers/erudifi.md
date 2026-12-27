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
  href: https://artifacts.apis.io/erudifi/security/erudifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erudifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erudifi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/erudifi
- group: company
  title: ''
  type: Blog
  url: https://danacita.co.id/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bukas.ph/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bukas.ph/terms/
- group: commercial
  href: https://artifacts.apis.io/erudifi/terms/erudifi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/erudifi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/erudifi/privacy/erudifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/erudifi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/erudifi/eligibility/erudifi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/erudifi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/erudifi/ai-preferences/erudifi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/erudifi-ai-preferences.yml
created: '2026-07-17'
description: 'ErudiFi (ErudiFi Pte. Ltd., formerly Dana Cita Pte. Ltd., a Singapore-registered company) is an education-financing technology company on a mission to expand access to affordable financial services for students across Southeast Asia. It operates two consumer lending platforms: Bukas in the Philippines, which provides secure, integrated tuition installment plans in partnership with top colleges and universities, and Danacita in Indonesia, a peer-to-peer education-financing platform registered with the OJK that funds diploma, bachelor''s, master''s, and short-course programs. ErudiFi is backed by investors including 500 Global and Helicap. The company maintains a small public GitHub presence (internal tooling, a data-quality checker, and a Danacita UI kit) but publishes no public developer API, OpenAPI specification, SDK, or MCP server.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/erudifi.png
layout: provider
modified: '2026-07-19'
name: Erudifi
nav: Providers
network: true
overview: 'Erudifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Education, Student Financing, and Lending.


  Erudifi''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/erudifi/erudifi-2026-07-25T213612.png
security:
- kind: domain-security
  name: Erudifi Domain Security
  slug: erudifi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: erudifi
tags:
- Company
- Fintech
- Education
- Student Financing
- Lending
- Financial Services
- Southeast Asia
website: https://erudifi.com
---
