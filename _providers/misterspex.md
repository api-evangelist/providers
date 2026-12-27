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
- group: company
  title: ''
  type: Website
  url: https://www.misterspex.de
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MisterSpex
- group: company
  title: ''
  type: Blog
  url: https://corporate.misterspex.com/en/media/
- group: operate
  title: ''
  type: Support
  url: https://corporate.misterspex.com/en/career/
- group: auth
  href: https://artifacts.apis.io/misterspex/security/misterspex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misterspex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/misterspex/security/misterspex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/misterspex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/misterspex/security/misterspex-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/misterspex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/misterspex/well-known/misterspex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/misterspex-security.txt
- group: agent
  href: https://artifacts.apis.io/misterspex/well-known/misterspex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misterspex-well-known.yml
created: '2026-07-17'
description: Mister Spex SE is a European online-first eyewear and optical retailer selling prescription glasses, sunglasses, and contact lenses across more than 100 premium, luxury, independent, and private-label brands. Founded in Berlin in 2007 and listed on the Frankfurt Stock Exchange, the company serves more than 8 million customers online in five countries and operates 65 stores in Germany plus a network of over 300 partner opticians. It was surfaced as a portfolio company of Point Nine and added to the API Evangelist network; the company publishes no public consumer or developer API, so this profile captures corporate identity and security-surface artifacts derived from live probes rather than an API catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/misterspex.png
layout: provider
modified: '2026-07-20'
name: MisterSpex
nav: Providers
network: true
overview: 'MisterSpex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Eyewear, Sunglasses, Contact Lenses, and Optician.


  MisterSpex''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/misterspex/misterspex-2026-08-07T183757.png
security:
- kind: domain-security
  name: MisterSpex Domain Security
  slug: misterspex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MisterSpex Vulnerability Disclosure
  slug: misterspex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: misterspex
tags:
- Company
- Eyewear
- Sunglasses
- Contact Lenses
- Optician
- E-Commerce
- Retail
website: https://www.misterspex.de
---
