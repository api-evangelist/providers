---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/deepstream-technologies/plans/deepstream-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepstream-technologies-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/deepstream-technologies/security/deepstream-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepstream-technologies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/deepstream-technologies/llms/deepstream-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepstream-technologies-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.deep.stream/
- group: operate
  title: Knowledge Base / Help Center
  type: Support
  url: https://knowledge.deepstreamtech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.deep.stream/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deep.stream/plans
- group: start
  title: ''
  type: Login
  url: https://onboarding.deepstreamtech.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepstreamtech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deep.stream/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deep.stream/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.deep.stream/contact
created: '2026-07-17'
description: DeepStream Technologies (deep.stream) is a London-based AI-enhanced eSourcing and source-to-contract platform for mid-market procurement teams. It digitalizes buyer-to-supplier sourcing with best-of-breed eRFx, supplier discovery, supplier pre-qualification, eAuctions, contract management, management reporting, and AI-driven RFP generation and conversational analytics, aiming to help procurement teams work faster, reduce risk, and gain visibility while keeping implementation simple. Customers include Walkers Shortbread, BrewDog, Abbott, and Free Now. DeepStream does not currently publish a public developer API, OpenAPI specification, or developer documentation; integrations with ERP and PO systems are delivered as a service. This profile was surfaced as a Techstars portfolio company and enriched with public company and infrastructure signals.
image: https://cdn.prod.website-files.com/62976fe97a37b9ac906d6603/68c19244954839ddd8fcbaeb_new%20thumbnail%20website.png
layout: provider
modified: '2026-07-18'
name: DeepStream Technologies
nav: Providers
network: true
overview: 'DeepStream Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, E-sourcing, RFx, and Source-to-Contract.


  DeepStream Technologies'' developer surface includes support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: DeepStream Technologies Plans Pricing
  plan_count: 2
  slug: deepstream-technologies-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepstream-technologies/deepstream-technologies-2026-07-25T211606.png
security:
- kind: domain-security
  name: DeepStream Technologies Domain Security
  slug: deepstream-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: deepstream-technologies
tags:
- Company
- Procurement
- E-sourcing
- RFx
- Source-to-Contract
- Supply Chain
- Sourcing
- Contract Management
- Software-as-a-Service
- Artificial Intelligence
website: https://www.deep.stream/
---
