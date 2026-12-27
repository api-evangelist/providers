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
  href: https://artifacts.apis.io/blacklane/security/blacklane-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blacklane-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/blacklane/llms/blacklane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blacklane-llms.txt
- group: auth
  href: https://artifacts.apis.io/blacklane/well-known/blacklane-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blacklane-security.txt
- group: auth
  href: https://artifacts.apis.io/blacklane/well-known/blacklane-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blacklane-help-security.txt
- group: agent
  href: https://artifacts.apis.io/blacklane/well-known/blacklane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blacklane-well-known.yml
- group: other
  href: https://artifacts.apis.io/blacklane/hosts/blacklane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blacklane-hosts.yml
- group: other
  href: https://artifacts.apis.io/blacklane/vendors/blacklane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blacklane-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blacklane.com/en/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.blacklane.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blacklane.com/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.blacklane.com/en/press/coverage/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.blacklane.com/en/press/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.blacklane.com/en/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.blacklane.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blacklane
- group: auth
  href: https://artifacts.apis.io/blacklane/security/blacklane-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blacklane-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blacklane/security/blacklane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blacklane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blacklane.com
- group: commercial
  href: https://artifacts.apis.io/blacklane/terms/blacklane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blacklane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blacklane/privacy/blacklane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blacklane-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/blacklane/ai-preferences/blacklane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blacklane-ai-preferences.yml
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.blacklane.com/openapi.json
  - status: 404
    url: https://help.blacklane.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: Blacklane is a global chauffeur service offering on‑demand rides, hourly hires, and city‑to‑city journeys in over 64 countries. Founded in 2011, the company provides premium transportation for business travelers, corporate clients, and individuals, emphasizing punctuality, safety, and a seamless booking experience through its web platform and mobile apps. Blacklane’s services include airport transfers, hourly car service, and long‑distance trips, all backed by professional drivers and a commitment to sustainability and customer satisfaction.
layout: provider
modified: '2026-09-29'
name: Blacklane
nav: Providers
network: true
overview: 'Blacklane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Ride Hailing, Chauffeur, and Business Travel.


  Blacklane''s developer surface includes support, changelog, engineering blog, documentation, and 17 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blacklane/blacklane-2026-11-03T121839.png
security:
- kind: domain-security
  name: Blacklane Domain Security
  slug: blacklane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blacklane Vulnerability Disclosure
  slug: blacklane-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blacklane
tags:
- Company
- Transportation
- Ride Hailing
- Chauffeur
- Business Travel
- Global
website: https://www.blacklane.com
---
