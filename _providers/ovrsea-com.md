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
api_count: 1
apis:
- description: OVRSEA provides a digital freight forwarding platform but no public machine‑readable API contract was found.
  name: OVRSEA API
  slug: ovrsea-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ovrsea-com/llms/ovrsea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ovrsea-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ovrsea-com/hosts/ovrsea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ovrsea-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ovrsea-com/vendors/ovrsea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ovrsea-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ovrsea.com/insights/guides
- group: auth
  href: https://artifacts.apis.io/ovrsea-com/security/ovrsea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovrsea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ovrsea.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ovrsea.com/ressources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ovrsea.com/politique-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ovrsea.com/conditions-utilisation
created: '2026-11-20'
description: OVRSEA is a digital freight forwarding and transport commissionaire offering a platform that combines AI-driven tools with expert logistics services. Operating in 15 countries with 64 offices, OVRSEA provides maritime, air, and parcel transport, stock management, customs procedures, and insurance solutions across industries such as pharma, luxury, health, and retail. The company emphasizes decarbonisation, real-time visibility, and rapid expert support to improve supply chain efficiency and sustainability.
image: https://cdn.prod.website-files.com/658040a64daaf3f2c9346395/65b8091d3bc85fcc0aed91e3_usecase-3-solution.webp
layout: provider
modified: '2026-11-20'
name: OVRSEA
nav: Providers
network: true
overview: 'OVRSEA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Artificial Intelligence, Supply Chain, and Transport.


  OVRSEA''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: OVRSEA Domain Security
  slug: ovrsea-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ovrsea-com
tags:
- Logistics
- Freight
- Artificial Intelligence
- Supply Chain
- Transport
website: https://www.ovrsea.com/
---
