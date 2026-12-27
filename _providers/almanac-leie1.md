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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Almanac API V1 (private beta) for programmatic workspace management: import files, move files and folders, view workspace users and groups, view and update document properties and access, and access a'
  name: Almanac API
  slug: almanac-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/almanac-leie1/security/almanac-leie1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almanac-leie1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://almanac.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.almanac.io/for/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.almanac.io/for/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.almanac.io/docs/
- group: operate
  title: ''
  type: Support
  url: mailto:support@almanac.io
- group: commercial
  title: ''
  type: Pricing
  url: https://almanac.io/pricing
- group: start
  title: ''
  type: Login
  url: https://almanac.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://get.almanac.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://get.almanac.io/privacy-policy
- group: operate
  href: https://artifacts.apis.io/almanac-leie1/changelog/almanac-leie1-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/almanac-leie1-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/almanac-leie1/terms/almanac-leie1-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/almanac-leie1-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/almanac-leie1/privacy/almanac-leie1-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/almanac-leie1-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/almanac-leie1/eligibility/almanac-leie1-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/almanac-leie1-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/almanac-leie1/ai-preferences/almanac-leie1-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/almanac-leie1-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/almanac-leie1/data-license/almanac-leie1-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/almanac-leie1-data-license.yml
created: '2026-07-17'
description: Almanac Labs, Inc. (almanac.io) is a San Francisco-based productivity company building an async collaboration platform positioned as "the fastest wiki and workflow tool ever built." Almanac consolidates a team's documents into an organized single source of truth, pairing a modern doc editor with version control, structured review/approval workflows, and reusable templates. Founded in 2017 and backed by General Catalyst, the company also ships the Almanac API (V1, private beta) for programmatic workspace management — importing files, moving files and folders, listing workspace users and groups, reading and updating document properties and access, and managing document and folder metadata. This profile was surfaced as a General Catalyst portfolio lead and enriched from Almanac's public marketing, developer help, changelog, and legal pages.
image: https://cdn.prod.website-files.com/5f46d1d4db469a4b6dfa3924/64137b08b73b4975427aa399_circle-logo-02.png
layout: provider
modified: '2026-07-18'
name: Almanac Leie1
nav: Providers
network: true
overview: 'Almanac Leie1 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Documents, Wiki, and Workflows.


  Almanac Leie1''s developer surface includes documentation, API reference, support, pricing, changelog, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/almanac-leie1/almanac-leie1-2026-07-25T195738.png
security:
- kind: domain-security
  name: Almanac Leie1 Domain Security
  slug: almanac-leie1-domain-security
  summary_line: TLSv1.3 · DMARC
slug: almanac-leie1
tags:
- Company
- Collaboration
- Documents
- Wiki
- Workflows
- Productivity
- Knowledge Management
website: https://almanac.io/
---
