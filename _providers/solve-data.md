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
- description: Solve Data provides a marketing automation platform with an API (details not publicly documented).
  name: Solve Data API
  slug: solve-data-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/solve-data/hosts/solve-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solve-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/solve-data/vendors/solve-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/solve-data-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.solve.io/release-notes
- group: auth
  href: https://artifacts.apis.io/solve-data/security/solve-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solve-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solve.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solve.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solve.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.solve.io/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solve.io/legal-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solve.io/legal-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solvedata
- group: commercial
  href: https://artifacts.apis.io/solve-data/terms/solve-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solve-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solve-data/privacy/solve-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solve-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solve-data/eligibility/solve-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solve-data-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solve-data/ai-preferences/solve-data-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solve-data-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solve-data/data-license/solve-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solve-data-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation is public HTML but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.solve.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Solve Data provides a marketing automation platform that simplifies content creation, message personalization, and campaign management. It removes complexity by offering reusable content blocks, intelligent frequency management, and real‑time analytics, helping brands deliver targeted messages without manual effort. The solution includes audience segmentation, decision engine, and audit trails, and is trusted by enterprises for scalable, data‑driven communications.
image: https://www.solve.io/_assets/v11/e6c6afa994c68c39f24f9a155dde719dca64dbaa.svg
layout: provider
modified: '2026-10-29'
name: Solve Data
nav: Providers
network: true
overview: 'Solve Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing Automation, Software-as-a-Service, Email Marketing, Customer Engagement, and Content Creation.


  Solve Data''s developer surface includes changelog, documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.48
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solve-data/solve-data-2026-11-03T143512.png
security:
- kind: domain-security
  name: Solve Data Domain Security
  slug: solve-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solve-data
tags:
- Marketing Automation
- Software-as-a-Service
- Email Marketing
- Customer Engagement
- Content Creation
website: https://solve.io/
---
