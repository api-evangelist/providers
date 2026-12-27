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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bottletech-net/security/bottletech-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bottletech-net-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bottletech-net/llms/bottletech-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bottletech-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/bottletech-net/well-known/bottletech-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bottletech-net-security.txt
- group: agent
  href: https://artifacts.apis.io/bottletech-net/well-known/bottletech-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bottletech-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/bottletech-net/hosts/bottletech-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bottletech-net-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bottletech.net/press
- group: auth
  href: https://artifacts.apis.io/bottletech-net/security/bottletech-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bottletech-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bottletech-net/security/bottletech-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bottletech-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bottletech.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bottletech.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bottletech.net/terms
- group: commercial
  href: https://artifacts.apis.io/bottletech-net/terms/bottletech-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bottletech-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bottletech-net/privacy/bottletech-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bottletech-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bottletech-net/eligibility/bottletech-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bottletech-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bottletech-net/ai-preferences/bottletech-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bottletech-net-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://bottletech.net/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: BottleTech is an Amman‑based technology company delivering AI‑driven automation, business systems and custom software solutions across Saudi Arabia, the UAE and Jordan. Their services span WhatsApp automation, CRM and POS integration, helping enterprises streamline operations and accelerate digital transformation.
image: https://bottletech.net/og.png
layout: provider
modified: '2026-11-02'
name: BottleTech
nav: Providers
network: true
overview: BottleTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Software, and Middle East.
random_paper: 2
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - jordan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BottleTech Domain Security
  slug: bottletech-net-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BottleTech Vulnerability Disclosure
  slug: bottletech-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bottletech-net
tags:
- Company
- Artificial Intelligence
- Automation
- Software
- Middle East
website: https://bottletech.net/
---
