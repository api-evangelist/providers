---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- description: API for MustertheForce platform, documented at the developer portal.
  name: MustertheForce API
  slug: mustertheforce-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mustertheforce-com/plans/mustertheforce-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mustertheforce-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mustertheforce-com/well-known/mustertheforce-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mustertheforce-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mustertheforce-com/hosts/mustertheforce-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mustertheforce-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mustertheforce-com/vendors/mustertheforce-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mustertheforce-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mustertheforce-com/security/mustertheforce-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mustertheforce-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mustertheforce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mustertheforce.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mustertheforce.com/recon
- group: start
  title: ''
  type: Login
  url: https://www.mustertheforce.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mustertheforce.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mustertheforce.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.mustertheforce.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mustertheforce.com/terms
- group: operate
  title: ''
  type: Releases
  url: https://www.mustertheforce.com/releases
coverage:
  checked: '2026-11-18'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.mustertheforce.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MustertheForce is a Salesforce marketplace platform that connects clients with vetted certified professionals to solve Salesforce problems. It offers hiring, gig posting, AI‑powered scoping, milestone‑protected payments, and NDA‑gated secure gigs. The service emphasizes certified expertise, transparent pricing, and dispute resolution through the MTF Shield.
image: https://www.mustertheforce.com/og-image-v2.png
layout: provider
modified: '2026-11-18'
name: MustertheForce
nav: Providers
network: true
overview: 'MustertheForce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Salesforce, Marketplace, Freelancing, Hiring, and Gig Platform.


  MustertheForce''s developer surface includes documentation, getting-started guide, pricing, support, and 10 more developer resources.'
plans:
- name: MustertheForce Plans Pricing
  plan_count: 2
  slug: mustertheforce-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MustertheForce Domain Security
  slug: mustertheforce-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mustertheforce-com
tags:
- Salesforce
- Marketplace
- Freelancing
- Hiring
- Gig Platform
website: https://mustertheforce.com/
---
