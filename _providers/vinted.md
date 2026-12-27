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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/vinted/security/vinted-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinted-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.vinted.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/vinted/security/vinted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinted-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vinted/well-known/vinted-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vinted-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vinted/well-known/vinted-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vinted-security.txt
- group: agent
  href: https://artifacts.apis.io/vinted/llms/vinted-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vinted-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.vinted.com
- group: operate
  title: ''
  type: Support
  url: https://www.vinted.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vinted.com/terms_and_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vinted.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://company.vinted.com/en/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vinted
- group: other
  href: https://artifacts.apis.io/vinted/privacy/vinted-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vinted-privacy-policy.yml
created: '2026-07-17'
description: Vinted is a European consumer-to-consumer (C2C) online marketplace for buying and selling secondhand clothes, shoes, accessories, and other lifestyle items, operating across web and mobile apps in dozens of markets. Founded in Vilnius, Lithuania, it is one of Europe's largest secondhand fashion platforms and is backed by Accel, Insight Partners, and Lightspeed Venture Partners. Vinted does not publish a public developer API, SDKs, or a developer portal; this API Evangelist profile captures the company's public identity, legal, and security (security.txt / domain-security) surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vinted.png
layout: provider
modified: '2026-07-21'
name: Vinted
nav: Providers
network: true
overview: 'Vinted is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, E-Commerce, and Secondhand.


  Vinted''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vinted/vinted-2026-09-02T165937.png
security:
- kind: domain-security
  name: Vinted Domain Security
  slug: vinted-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Vinted Vulnerability Disclosure
  slug: vinted-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vinted
tags:
- Company
- Consumer
- Marketplace
- E-Commerce
- Secondhand
- Fashion
- C2C
- Europe
website: https://www.vinted.com
---
