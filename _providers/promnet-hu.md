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
  href: https://artifacts.apis.io/promnet-hu/security/promnet-hu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/promnet-hu-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/promnet-hu/llms/promnet-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promnet-hu-llms.txt
- group: auth
  href: https://artifacts.apis.io/promnet-hu/well-known/promnet-hu-start-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promnet-hu-start-security.txt
- group: auth
  href: https://artifacts.apis.io/promnet-hu/well-known/promnet-hu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promnet-hu-security.txt
- group: auth
  href: https://artifacts.apis.io/promnet-hu/well-known/promnet-hu-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promnet-hu-api-security.txt
- group: agent
  href: https://artifacts.apis.io/promnet-hu/well-known/promnet-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promnet-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/promnet-hu/hosts/promnet-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promnet-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/promnet-hu/vendors/promnet-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promnet-hu-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Reload
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com
- group: auth
  href: https://artifacts.apis.io/promnet-hu/security/promnet-hu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promnet-hu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promnet-hu/security/promnet-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promnet-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promnet.hu/
- group: company
  title: ''
  type: Blog
  url: https://promnet.hu/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promnet.hu/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promnet.hu/en/terms
created: '2026-11-21'
description: Weboldal, jogi dokumentumok (ÁSZF, adatkezelési tájékoztató, impresszum, cookie-banner) és ingyenes adózási kalkulátorok magyar kisvállalkozóknak. 2008 óta. PromNET provides free legal document generators and tax calculators for Hungarian small businesses, offering terms of service, privacy policy, and accounting tools.
image: https://promnet.hu/og-default.png
layout: provider
modified: '2026-11-21'
name: PromNET
nav: Providers
network: true
overview: 'PromNET is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Finance, Tools, and Hungary.


  PromNET''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 14.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: PromNET Domain Security
  slug: promnet-hu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PromNET Vulnerability Disclosure
  slug: promnet-hu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: promnet-hu
tags:
- Company
- Legal
- Finance
- Tools
- Hungary
website: https://promnet.hu/
---
