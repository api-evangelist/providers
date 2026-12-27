---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://walkerandcompany.com'', ''status'': 301, ''note'': ''declared website redirects to https://getbevel.com/ — a different registrable domain (walkerandcompany.com -> getbevel.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  title: Procter & Gamble
  type: ParentCompany
  url: https://apis.io/providers/procter-and-gamble/
- group: auth
  href: https://artifacts.apis.io/walkerco/security/walkerco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/walkerco-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.pg.com
- group: auth
  href: https://artifacts.apis.io/walkerco/security/walkerco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walkerco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walkerandcompany.com
- group: company
  title: ''
  type: Website
  url: https://getbevel.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getbevel.com
- group: start
  title: ''
  type: Login
  url: https://getbevel.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WalkerAndCoBrandsInc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbevel.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbevel.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/walkerco/well-known/walkerco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/walkerco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/walkerco/well-known/walkerco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/walkerco-security.txt
created: '2026-07-17'
description: Walker & Company Brands (WalkerCo) is a health and beauty company founded by Tristan Walker that designs grooming and personal-care products for people of color. Its flagship brand, Bevel, sells shaving systems, razors, skin, hair, and beard-care products direct-to-consumer, and the company also operates the FORM hair-care line. Walker & Company was acquired by Procter & Gamble in 2018 and its storefronts run on Shopify. The company does not publish a public developer API or developer portal; its programmatic surface is limited to the Shopify-provided Customer Account OAuth/OIDC endpoints on the Bevel storefront and an internal-tooling GitHub organization. This profile was surfaced as a 500 Global portfolio company and enriched from public web sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walkerco.png
layout: provider
modified: '2026-07-21'
name: WalkerCo
nav: Providers
network: true
overview: WalkerCo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health and Beauty, Consumer Products, E-Commerce, and Grooming.
random_paper: 16
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 12.1
      score: 21.2
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/walkerco/walkerco-2026-09-02T170407.png
security:
- kind: domain-security
  name: WalkerCo Domain Security
  slug: walkerco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WalkerCo Vulnerability Disclosure
  slug: walkerco-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: walkerco
tags:
- Company
- Health and Beauty
- Consumer Products
- E-Commerce
- Grooming
- Personal Care
- Shopify
- Direct to Consumer
website: https://walkerandcompany.com
---
