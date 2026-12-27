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
- group: auth
  href: https://artifacts.apis.io/softpro/security/softpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softpro-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/softpro
- group: company
  title: ''
  type: Website
  url: https://www.softprocorp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.softprocorp.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.softprocorp.com/become-a-partner/
- group: operate
  title: ''
  type: Support
  url: https://www.softprocorp.com/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.softprocorp.com/
- group: other
  title: ''
  type: ProductPage
  url: https://www.softprocorp.com/real-estate-software-solutions/softpro-360-data-integration/
- group: other
  title: ''
  type: ProductPage
  url: https://info.softprocorp.com/resources-for-softpro-sync-integration-in-softpro-360
created: '2026-07-04'
description: SoftPro is the market-leading provider of title, escrow, and real estate closing software, used by title agents, escrow officers, and closing attorneys to produce settlement documents, manage closing files, and disburse funds. SoftPro 360 is its integrated vendor marketplace, a business exchange built into the SoftPro desktop and hosted products that lets users order title, escrow, and closing products and services - e-recording, closing protection letters and policy jackets, remote online notarization, eClosings, lien releases, property records, tax certificates, identity verification, and wire-fraud protection - from 100+ integrated service providers without leaving their SoftPro file, with order data flowing automatically back into the file. Partner and vendor integration with SoftPro 360 is delivered through a partner-gated web-service integration secured with API keys; SoftPro does not publish an open, self-service developer API or public API reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/softpro.png
layout: provider
modified: '2026-07-25'
name: SoftPro
nav: Providers
network: true
overview: 'SoftPro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Title Insurance, Escrow, Real Estate Closing, Settlement, and Title Production.


  SoftPro''s developer surface includes documentation, signup flow, support, engineering blog, and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/softpro/softpro-2026-09-02T160058.png
security:
- kind: domain-security
  name: SoftPro Domain Security
  slug: softpro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: softpro
tags:
- Title Insurance
- Escrow
- Real Estate Closing
- Settlement
- Title Production
- SoftPro 360
- Integration Marketplace
- Partner API
website: https://www.softprocorp.com/
---
