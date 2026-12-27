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
api_count: 1
apis:
- description: Alluvia provides an ERP integration and EDI automation platform that simplifies data integration for fast‑growing companies. Their solutions remove costly development work, unpredictable timelines, an
  name: Alluvia API
  slug: alluvia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/alluviaplatform/well-known/alluviaplatform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alluviaplatform-well-known.yml
- group: other
  href: https://artifacts.apis.io/alluviaplatform/hosts/alluviaplatform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alluviaplatform-hosts.yml
- group: other
  href: https://artifacts.apis.io/alluviaplatform/vendors/alluviaplatform-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alluviaplatform-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alluviaplatform/security/alluviaplatform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alluviaplatform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alluviaplatform.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.alluviaplatform.com/
- group: operate
  title: ''
  type: Support
  url: https://alluviaplatform.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://alluviaplatform.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://alluviaplatform.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://alluviaplatform.com/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alluviaplatform.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alluviaplatform.com/privacy/
- group: auth
  href: https://artifacts.apis.io/alluviaplatform/security/alluviaplatform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alluviaplatform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alluviaplatform.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.alluviaplatform.com/
- group: operate
  title: ''
  type: Support
  url: https://alluviaplatform.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://alluviaplatform.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://alluviaplatform.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://alluviaplatform.com/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alluviaplatform.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alluviaplatform.com/privacy/
- group: other
  href: https://artifacts.apis.io/alluviaplatform/privacy/alluviaplatform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alluviaplatform-privacy-policy.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://alluviaplatform.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: Alluvia provides an ERP integration and EDI automation platform that simplifies data integration for fast‑growing companies. Their solutions remove costly development work, unpredictable timelines, and rigid systems by offering pre‑built connectors, automated compliance, and scalable automation. Alluvia serves over 500 companies across industries, delivering real‑time sync, flexible workflows, and a partner‑focused approach to integration challenges.
image: https://alluviaplatform.com/wp-content/uploads/2025/08/og-image.jpg
layout: provider
modified: '2026-10-19'
name: Alluvia
nav: Providers
network: true
overview: 'Alluvia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, ERP, EDI, and Automation.


  Alluvia''s developer surface includes support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/alluviaplatform/alluviaplatform-2026-11-03T120703.png
security:
- kind: domain-security
  name: Alluvia Domain Security
  slug: alluviaplatform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alluviaplatform
tags:
- Company
- Integration
- ERP
- EDI
- Automation
website: https://alluviaplatform.com/
---
