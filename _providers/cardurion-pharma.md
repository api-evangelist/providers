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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cardurion-pharma/well-known/cardurion-pharma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardurion-pharma-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardurion-pharma/hosts/cardurion-pharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardurion-pharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardurion-pharma/vendors/cardurion-pharma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardurion-pharma-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cardurion.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://cardurion.com/about-cardurion/leadership/
- group: auth
  href: https://artifacts.apis.io/cardurion-pharma/security/cardurion-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardurion-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardurion.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardurion.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardurion.com/terms
- group: operate
  title: ''
  type: Support
  url: https://cardurion.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/cardurion-pharma/terms/cardurion-pharma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardurion-pharma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardurion-pharma/privacy/cardurion-pharma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardurion-pharma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardurion-pharma/eligibility/cardurion-pharma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardurion-pharma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardurion-pharma/ai-preferences/cardurion-pharma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardurion-pharma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardurion-pharma/data-license/cardurion-pharma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardurion-pharma-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite probing known hosts and documentation pages.
  evidence:
  - status: 200
    url: https://cardurion.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cardurion Pharma is a cardiovascular-focused biopharmaceutical company developing novel therapeutics for heart disease. It translates expertise in cardiovascular signaling pathways into groundbreaking treatments, acquiring assets, discovering new targets, and advancing programs such as PDE9 and CaMKII inhibitors. The company aims to address unmet patient needs through innovative drug candidates and expanded access programs, with a pipeline spanning multiple therapeutic areas.
layout: provider
modified: '2026-10-07'
name: Cardurion Pharma
nav: Providers
network: true
overview: 'Cardurion Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Cardiovascular, Therapeutics, and Drug Development.


  Cardurion Pharma''s developer surface includes support and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardurion-pharma/cardurion-pharma-2026-11-03T123318.png
security:
- kind: domain-security
  name: Cardurion Pharma Domain Security
  slug: cardurion-pharma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardurion-pharma
tags:
- Company
- Biopharma
- Cardiovascular
- Therapeutics
- Drug Development
website: https://cardurion.com
---
