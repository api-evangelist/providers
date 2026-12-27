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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://atlas-invest.co/feed/
- group: agent
  href: https://artifacts.apis.io/atlas-invest/well-known/atlas-invest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlas-invest-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlas-invest/hosts/atlas-invest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlas-invest-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlas-invest/vendors/atlas-invest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlas-invest-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atlas-invest/security/atlas-invest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-invest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlas-invest.co
- group: company
  title: ''
  type: Blog
  url: https://atlas-invest.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://atlas-invest.co/about-us/
- group: docs
  title: ''
  type: APIReference
  url: https://atlas-invest.co/about-us/
- group: operate
  title: ''
  type: Support
  url: https://atlas-invest.co/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlas-invest.co/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlas-invest.co/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/atlas-invest/workspace/atlas-invest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atlas-invest
- group: commercial
  href: https://artifacts.apis.io/atlas-invest/terms/atlas-invest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlas-invest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlas-invest/privacy/atlas-invest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlas-invest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlas-invest/eligibility/atlas-invest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlas-invest-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atlas-invest/data-license/atlas-invest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlas-invest-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract found on discovered hosts.
  evidence:
  - status: 200
    url: https://backoffice.atlas-invest.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Atlas Invest is an AI‑powered bridge lending platform that provides commercial real‑estate bridge loans and private credit solutions. Leveraging proprietary AI, deep industry expertise, and institutional capital, it connects brokers, borrowers, and investors to streamline deal flow, accelerate underwriting, and deliver transparent, fast financing for multifamily and mixed‑use properties across the United States.
layout: provider
modified: '2026-10-06'
name: Atlas Invest
nav: Providers
network: true
overview: 'Atlas Invest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bridge Lending, Real Estate, and Artificial Intelligence.


  Atlas Invest''s developer surface includes engineering blog, documentation, API reference, support, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas-invest/atlas-invest-2026-10-11T100703.png
security:
- kind: domain-security
  name: Atlas Invest Domain Security
  slug: atlas-invest-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atlas-invest
tags:
- Company
- Fintech
- Bridge Lending
- Real Estate
- Artificial Intelligence
- Private Credit
website: https://atlas-invest.co
---
