---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/florence-ebinder/security/florence-ebinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/florence-ebinder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.florencehc.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/florence-healthcare
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlorenceHC
- group: docs
  title: ''
  type: Documentation
  url: https://www.florencehc.com/products/sitelink/
- group: start
  title: ''
  type: SignUp
  url: https://www.florencehc.com/sign-in-4/
- group: operate
  title: ''
  type: Contact
  url: https://www.florencehc.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.florencehc.com/products/ebinders/
created: '2026-07-05'
description: Florence Healthcare provides eRegulatory and clinical-trial site enablement software for research sites, sponsors, and CROs. Its eBinders product is an electronic investigator site file (eISF) and participant binder platform that replaces paper regulatory binders with structured, compliant, 21 CFR Part 11 workflows; eTMF manages the sponsor-side trial master file; and SiteLink connects a network of 10,000+ investigator sites across 44+ countries to sponsors and CROs for remote site access, monitoring, document exchange, and source data verification. Florence describes an "open API" for eBinders, eTMF, and SiteLink that supports connected management of roles and permissions, inbound and outbound document exchange, and document status reporting across regulatory and source documents. Access to the API is partner- and customer-gated - it is granted through Florence's integration and partnership programs rather than a self-service public developer portal, and no public API reference,
  OpenAPI description, or base URL is published as of this writing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/florence-ebinder.png
layout: provider
modified: '2026-07-25'
name: Florence Healthcare
nav: Providers
network: true
overview: 'Florence Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Trials, E Regulatory, eISF, E Binders, and eTMF.


  Florence Healthcare''s developer surface includes documentation, signup flow, pricing, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/florence-ebinder/florence-ebinder-2026-07-25T214822.png
security:
- kind: domain-security
  name: Florence Healthcare Domain Security
  slug: florence-ebinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: florence-ebinder
tags:
- Clinical Trials
- E Regulatory
- eISF
- E Binders
- eTMF
- Clinical Research
- Healthcare
- Life Sciences
- Document Management
- Partner API
website: https://www.florencehc.com/
---
