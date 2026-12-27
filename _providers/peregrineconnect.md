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
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SOAP service for customer operations as defined in the WSDL
  name: CustomerService
  slug: customerservice
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/peregrineconnect/well-known/peregrineconnect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peregrineconnect-well-known.yml
- group: other
  href: https://artifacts.apis.io/peregrineconnect/hosts/peregrineconnect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peregrineconnect-hosts.yml
- group: other
  href: https://artifacts.apis.io/peregrineconnect/vendors/peregrineconnect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peregrineconnect-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.peregrineconnect.com/services/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peregrineconnect.com/about-peregrine/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.peregrineconnect.com/about-peregrine/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.peregrineconnect.com/products/neuron-esb/management/
- group: docs
  title: ''
  type: Documentation
  url: https://www.peregrineconnect.com/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PeregrineConnect
- group: auth
  href: https://artifacts.apis.io/peregrineconnect/security/peregrineconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peregrineconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peregrineconnect.com/
- group: other
  href: https://artifacts.apis.io/peregrineconnect/privacy/peregrineconnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peregrineconnect-privacy-policy.yml
created: '2026-10-21'
description: Peregrine Connect offers an industry‑leading API, application, and workflow integration platform that simplifies messaging, system integration, and web service enablement. It helps companies accelerate integration projects, reduce costs, and improve operational efficiency with a flexible, high‑performance solution. Free 30‑day trial available.
image: https://www.peregrineconnect.com/wp-content/uploads/2021/06/Image-for-SEO-website.jpg
layout: provider
modified: '2026-10-21'
name: Peregrine
nav: Providers
network: true
overview: 'Peregrine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, API Platform, Workflows, Automation, and Enterprise.


  Peregrine''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peregrineconnect/peregrineconnect-2026-11-03T141129.png
security:
- kind: domain-security
  name: Peregrine Domain Security
  slug: peregrineconnect-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peregrineconnect
tags:
- Integration
- API Platform
- Workflows
- Automation
- Enterprise
website: https://peregrineconnect.com/
---
