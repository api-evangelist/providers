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
- group: agent
  href: https://artifacts.apis.io/ancana/llms/ancana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ancana-llms.txt
- group: other
  href: https://artifacts.apis.io/ancana/hosts/ancana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ancana-hosts.yml
- group: build
  href: https://artifacts.apis.io/ancana/integrations/ancana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ancana-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ancanaliving.com/
- group: company
  title: ''
  type: About
  url: https://ancanaliving.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://ancanaliving.com/blog
- group: operate
  title: ''
  type: Support
  url: https://ancanaliving.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://ancanaliving.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ancanaliving.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ancana/
- group: auth
  href: https://artifacts.apis.io/ancana/security/ancana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ancana-domain-security.yml
created: '2026-12-09'
description: Ancana (Ancana Living) is a Mexico City-based, Y Combinator-backed company that sells fractional co-ownership of professionally managed luxury vacation homes in destinations across Mexico, Spain and the United States, including Los Cabos, Riviera Maya, San Miguel de Allende, Madrid and Vail. Owners buy a share of a home, use it on their own schedule, can rent unused weeks through Ancana's rental program, and can swap stays through a ThirdHome partnership. Ancana publishes no public developer API or developer documentation on its website.
image: https://ancanaliving.com/images/home-desk.png
layout: provider
modified: '2026-12-09'
name: Ancana
nav: Providers
network: true
overview: 'Ancana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Co-Ownership, Vacation Homes, and Fractional Ownership.


  Ancana''s developer surface includes engineering blog, support, FAQ, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ancana Domain Security
  slug: ancana-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ancana
tags:
- Company
- Real Estate
- Co-Ownership
- Vacation Homes
- Fractional Ownership
- PropTech
- Property Management
website: https://ancanaliving.com/
---
