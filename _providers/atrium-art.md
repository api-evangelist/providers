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
  href: https://artifacts.apis.io/atrium-art/llms/atrium-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atrium-art-llms.txt
- group: agent
  href: https://artifacts.apis.io/atrium-art/well-known/atrium-art-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atrium-art-well-known.yml
- group: other
  href: https://artifacts.apis.io/atrium-art/hosts/atrium-art-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atrium-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/atrium-art/vendors/atrium-art-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atrium-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atrium.art/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atrium.art/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atrium.art/
- group: auth
  href: https://artifacts.apis.io/atrium-art/security/atrium-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atrium-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atrium.art/
- group: commercial
  href: https://artifacts.apis.io/atrium-art/terms/atrium-art-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atrium-art-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atrium-art/privacy/atrium-art-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atrium-art-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atrium-art/eligibility/atrium-art-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atrium-art-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atrium-art/ai-preferences/atrium-art-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atrium-art-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atrium-art/data-license/atrium-art-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atrium-art-data-license.yml
created: '2026-10-22'
description: Atrium creates original characters, stories, and worlds designed to inspire lasting fandom and become defining entertainment franchises. The company focuses on building character IP, offering tools for creators, and leveraging NFTs and digital assets to monetize and expand these universes. Atrium aims to empower creators with APIs and platforms that enable seamless integration of character content across media, games, and experiences. Backed by electric-capital, Atrium is positioned at the intersection of entertainment, technology, and community-driven storytelling.
image: https://atrium.art/images/metaImg.png
layout: provider
modified: '2026-10-22'
name: Atrium
nav: Providers
network: true
overview: 'Atrium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, and Interoperability.


  Atrium''s developer surface includes documentation and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atrium-art/atrium-art-2026-11-03T121255.png
security:
- kind: domain-security
  name: Atrium Domain Security
  slug: atrium-art-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atrium-art
tags:
- Company
- Healthcare
- Digital Health
- Interoperability
website: https://atrium.art/
---
