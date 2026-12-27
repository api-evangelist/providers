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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Useanything API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-10-21); not the provider''s own document.'
  name: Useanything API
  slug: useanything-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/useanything/vendors/useanything-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useanything-vendors.yml
- group: design
  href: https://artifacts.apis.io/useanything/rules/useanything-rules.yml
  title: ''
  type: Spectral
  url: rules/useanything-rules.yml
- group: design
  href: https://artifacts.apis.io/useanything/vocabulary/useanything-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useanything-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/useanything/changelog/useanything-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/useanything-changelog.yml
- group: design
  href: https://artifacts.apis.io/useanything/conformance/useanything-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useanything-conformance.yml
- group: other
  href: https://artifacts.apis.io/useanything/hosts/useanything-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useanything-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.useanything.com/mobile/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.useanything.com/mobile/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mintplex-Labs
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.anythingllm.com/changelog/overview
- group: company
  title: ''
  type: Blog
  url: https://anythingllm.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anythingllm.com/setup/embedder-configuration/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useanything.com/
- group: company
  title: ''
  type: Website
  url: https://useanything.com/
- group: auth
  href: https://artifacts.apis.io/useanything/security/useanything-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useanything-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/useanything/terms/useanything-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/useanything-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/useanything/privacy/useanything-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/useanything-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/useanything/eligibility/useanything-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/useanything-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/useanything/data-license/useanything-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/useanything-data-license.yml
created: '2026-10-21'
description: Useanything is a placeholder company currently lacking publicly available documentation or a dedicated website. It appears in the API Evangelist harvest backlog without verifiable online presence, and no concrete API specifications or developer resources have been identified.
image: https://anythingllm.com/share-card.png
layout: provider
modified: '2026-10-21'
name: Useanything
nav: Providers
network: true
overview: 'Useanything is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Placeholder, and API-Evangelist.


  The Useanything catalog on APIs.io includes 1 Spectral governance ruleset.


  Useanything''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Useanything API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: useanything-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 23.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/useanything/useanything-2026-11-03T145516.png
security:
- kind: domain-security
  name: Useanything Domain Security
  slug: useanything-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: useanything
tags:
- Company
- Placeholder
- API-Evangelist
website: https://useanything.com/
---
