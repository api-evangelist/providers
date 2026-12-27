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
  href: https://artifacts.apis.io/bluewhite/well-known/bluewhite-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bluewhite-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/bluewhite/well-known/bluewhite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluewhite-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/bluewhite/hosts/bluewhite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluewhite-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluewhite/vendors/bluewhite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluewhite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluewhite.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluewhite.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bluewhite.ai/press
- group: company
  title: ''
  type: Blog
  url: https://www.bluewhite.ai/blog
- group: auth
  href: https://artifacts.apis.io/bluewhite/security/bluewhite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluewhite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bluewhite/security/bluewhite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluewhite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluewhite.ai/
- group: commercial
  href: https://artifacts.apis.io/bluewhite/terms/bluewhite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluewhite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluewhite/privacy/bluewhite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluewhite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluewhite/eligibility/bluewhite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluewhite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluewhite/ai-preferences/bluewhite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluewhite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bluewhite/data-license/bluewhite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluewhite-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: No public developer program or API documentation is provided; attempts to fetch OpenAPI spec returned 404.
  evidence:
  - status: 404
    url: https://www.bluewhite.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-09-29'
description: Bluewhite is an AI‑powered autonomy company delivering off‑road autonomous solutions for critical defense missions. Their platform automates high‑risk, labor‑intensive operations such as combat logistics, route clearance, and border security, enabling frontline units to operate safely and efficiently. With over 100,000 autonomous operating hours and a modular, interoperable stack, Bluewhite provides scalable, software‑driven autonomy for defense forces worldwide.
layout: provider
modified: '2026-09-29'
name: Bluewhite
nav: Providers
network: true
overview: 'Bluewhite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Autonomy, Defense, and Robotics.


  Bluewhite''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bluewhite Domain Security
  slug: bluewhite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bluewhite Vulnerability Disclosure
  slug: bluewhite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bluewhite
tags:
- Company
- Artificial Intelligence
- Autonomy
- Defense
- Robotics
website: https://www.bluewhite.ai/
---
