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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/crytek/llms/crytek-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crytek-llms.txt
- group: agent
  href: https://artifacts.apis.io/crytek/well-known/crytek-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crytek-well-known.yml
- group: other
  href: https://artifacts.apis.io/crytek/hosts/crytek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crytek-hosts.yml
- group: other
  href: https://artifacts.apis.io/crytek/vendors/crytek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crytek-vendors.yml
- group: build
  href: https://artifacts.apis.io/crytek/packages/crytek-packages.yml
  title: ''
  type: SDKs
  url: packages/crytek-packages.yml
- group: build
  href: https://artifacts.apis.io/crytek/packages/crytek-packages.yml
  title: ''
  type: Packages
  url: packages/crytek-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.crytek.com/news/hunt-showdown-update-112-delivers-new-player-onboarding-tutorials-adds-questlines-with-all-new-rewards-and-more
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CRYTEK
- group: auth
  href: https://artifacts.apis.io/crytek/security/crytek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crytek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crytek.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.crytek.com/cryengine
- group: operate
  title: ''
  type: Support
  url: https://www.crytek.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.crytek.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crytek.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crytek.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/crytek/terms/crytek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crytek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crytek/privacy/crytek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crytek-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crytek/eligibility/crytek-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crytek-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crytek/ai-preferences/crytek-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crytek-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crytek/data-license/crytek-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crytek-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: Crytek's website provides no developer API documentation or program.
  evidence:
  - status: 200
    url: https://www.crytek.com
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: 'Crytek is a German video game developer and publisher, known for creating the CryEngine and titles such as Far Cry, Crysis, and Hunt: Showdown. The company focuses on cutting‑edge graphics technology and immersive gaming experiences, operating globally with offices in Frankfurt, Berlin, and international studios. Crytek provides developer tools, game updates, and community support through its official website and various digital platforms.'
image: https://www.crytek.com/static/logo.png
layout: provider
modified: '2026-10-11'
name: Crytek
nav: Providers
network: true
overview: 'Crytek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Games, Game Development, Cry Engine, and Gaming.


  Crytek''s developer surface includes getting-started guide, documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/crytek/crytek-2026-11-03T125722.png
security:
- kind: domain-security
  name: Crytek Domain Security
  slug: crytek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crytek
tags:
- Company
- Video Games
- Game Development
- Cry Engine
- Gaming
website: https://www.crytek.com
---
