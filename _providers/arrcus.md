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
  href: https://artifacts.apis.io/arrcus/security/arrcus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrcus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arrcus.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Arrcus
- group: start
  title: ''
  type: Portal
  url: https://customerportal.arrcus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://customerportal.arrcus.com/s/
- group: operate
  title: ''
  type: Support
  url: https://arrcus.com/support-overview
- group: company
  title: ''
  type: Blog
  url: https://arrcus.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arrcus.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arrcus.com/terms
- group: commercial
  href: https://artifacts.apis.io/arrcus/terms/arrcus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arrcus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arrcus/privacy/arrcus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrcus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arrcus/eligibility/arrcus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arrcus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arrcus/data-license/arrcus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arrcus-data-license.yml
created: '2026-07-17'
description: Arrcus is an AI-native networking software company that builds policy-driven routing, switching, and AI fabric spanning the edge, datacenter, and cloud. Its flagship ArcOS network operating system runs on merchant-silicon hardware and is complemented by ArcRR (scale-out route reflector), ArcIQ (analytics and visibility), ACE / ACE-AI (the Arrcus Connected Edge control and AI-networking platform), AINF (Arrcus Inference Network Fabric), and the TGAX AI switch. Arrcus targets GPU cluster connectivity for AI training and low-latency inferencing networks that reduce token cost. The company is venture backed by General Catalyst and Lightspeed Venture Partners. It exposes a login-gated customer portal and academy rather than a public developer API; no public OpenAPI, SDKs, or hosted API surface were found during enrichment.
image: https://avatars.githubusercontent.com/u/22456709?v=4
layout: provider
modified: '2026-07-18'
name: Arrcus
nav: Providers
network: true
overview: 'Arrcus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Networking, Network Operating System, and Routing.


  Arrcus'' developer surface includes developer portal, documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.8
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
screenshot: https://apis.io/screenshots/arrcus/arrcus-2026-07-25T201254.png
security:
- kind: domain-security
  name: Arrcus Domain Security
  slug: arrcus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arrcus
tags:
- Company
- Enterprise
- Networking
- Network Operating System
- Routing
- Switching
- Artificial Intelligence
- AI Infrastructure
- Edge Computing
- Cloud
website: https://www.arrcus.com
---
