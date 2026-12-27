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
  href: https://artifacts.apis.io/stammbiotech/llms/stammbiotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stammbiotech-llms.txt
- group: other
  href: https://artifacts.apis.io/stammbiotech/hosts/stammbiotech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stammbiotech-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.stamm.bio/
- group: auth
  href: https://artifacts.apis.io/stammbiotech/security/stammbiotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stammbiotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stamm.bio/
- group: company
  title: ''
  type: Blog
  url: https://www.stamm.bio/blog/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.stamm.bio/cookie-policy/
- group: company
  title: ''
  type: Careers
  url: https://stammbio.bamboohr.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stammbiotech/
created: '2026-12-22'
description: Stämm (Stämmbiotech, stamm.bio) is a biotechnology company focused on advanced biomanufacturing for biologics and cell therapies. It builds a high-throughput continuous bioprocessor for biologics production, offers bioengineering services for cell line development for clinical and commercial manufacturing, and develops Bio AI pipelines that use generative models over multi-omics data to predict cell behavior. No public developer API, documentation or API reference was found on its site.
image: https://www.stamm.bio/wp-content/themes/stamm/dist/img/st_logo_green.svg
layout: provider
modified: '2026-12-24'
name: Stämm
nav: Providers
network: true
overview: 'Stämm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biomanufacturing, Bioprocessing, and Cell Therapy.


  Stämm''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stämm Domain Security
  slug: stammbiotech-domain-security
  summary_line: TLSv1.3
slug: stammbiotech
tags:
- Company
- Biotechnology
- Biomanufacturing
- Bioprocessing
- Cell Therapy
- Biologics
- Artificial Intelligence
website: https://www.stamm.bio/
---
