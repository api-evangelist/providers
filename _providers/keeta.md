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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/keeta/llms/keeta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keeta-llms.txt
- group: agent
  href: https://artifacts.apis.io/keeta/well-known/keeta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keeta-well-known.yml
- group: other
  href: https://artifacts.apis.io/keeta/hosts/keeta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keeta-hosts.yml
- group: other
  href: https://artifacts.apis.io/keeta/vendors/keeta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keeta-vendors.yml
- group: auth
  href: https://artifacts.apis.io/keeta/security/keeta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keeta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keeta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keeta.com/
- group: company
  title: ''
  type: Blog
  url: https://keeta.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keetanetwork
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.keeta.com/other-documentation/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keeta.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keeta.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keeta.com/introduction/start-developing
- group: commercial
  href: https://artifacts.apis.io/keeta/terms/keeta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keeta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keeta/privacy/keeta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keeta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keeta/eligibility/keeta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keeta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/keeta/ai-preferences/keeta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/keeta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/keeta/data-license/keeta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keeta-data-license.yml
created: '2026-10-21'
description: Keeta provides a unifying layer for modern global finance, offering flexible APIs that connect institutions to digital payment, crypto, and investment services. Their platform supports high‑volume transactions, cross‑chain stablecoin transfers, and compliance‑focused onboarding, aiming to modernize legacy financial stacks with scalable, secure solutions.
image: https://framerusercontent.com/images/uPVrPTyyj7GeaNFrnLnIm7fqxM.png
layout: provider
modified: '2026-10-21'
name: Keeta
nav: Providers
network: true
overview: 'Keeta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Payments, and Fintech.


  Keeta''s developer surface includes documentation, engineering blog, getting-started guide, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keeta/keeta-2026-11-03T134348.png
security:
- kind: domain-security
  name: Keeta Domain Security
  slug: keeta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: keeta
tags:
- Company
- Finance
- Payments
- Fintech
website: https://keeta.com/
---
