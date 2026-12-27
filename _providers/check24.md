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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/check24/llms/check24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/check24-llms.txt
- group: other
  href: https://artifacts.apis.io/check24/hosts/check24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/check24-hosts.yml
- group: build
  href: https://artifacts.apis.io/check24/integrations/check24-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/check24-integration-edges.yml
- group: start
  title: ''
  type: SignUp
  url: https://werkstattpartner.auto.check24.de/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.check24.de/news/autoren/
- group: auth
  href: https://artifacts.apis.io/check24/security/check24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/check24-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.check24.de
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CHECK24
- group: operate
  title: ''
  type: Support
  url: https://www.check24.de/unternehmen/kontakt/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.check24.de/popup/datenschutz-check24-gmbh/
- group: other
  href: https://artifacts.apis.io/check24/privacy/check24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/check24-privacy-policy.yml
coverage:
  checked: '2026-12-08'
  detail: No public developer program or API documentation found on the provider's website.
  evidence:
  - status: 200
    url: https://www.check24.de
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: CHECK24 is Germany's largest online comparison portal (Vergleichsportal), founded in 1999 and headquartered in Munich. It lets more than 20 million customers compare prices and switch providers across over 50 categories, including car, life and health insurance, loans and bank accounts, electricity and gas, DSL and mobile tariffs, travel, rental cars, and online shopping. CHECK24 runs its own comparison calculators and a licensed bank (CHECK24 Bank), and integrates partner providers such as Allianz Direct through API-based connections. Backed by Accel, it is profiled in the API Evangelist network as a consumer company. CHECK24 maintains a verified GitHub organization and a GenDev developer scholarship program but publishes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/check24.png
layout: provider
modified: '2026-07-18'
name: Check24
nav: Providers
network: true
overview: 'Check24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Comparison, Insurance, and Fintech.


  Check24''s developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 16.6
      score: 7.1
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/check24/check24-2026-07-25T205132.png
security:
- kind: domain-security
  name: Check24 Domain Security
  slug: check24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: check24
tags:
- Company
- Consumer
- Comparison
- Insurance
- Fintech
- Marketplace
- Price Comparison
- Germany
website: https://www.check24.de
---
