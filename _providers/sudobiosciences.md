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
- group: other
  href: https://artifacts.apis.io/sudobiosciences/hosts/sudobiosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sudobiosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/sudobiosciences/vendors/sudobiosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sudobiosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sudobiosciences/security/sudobiosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sudobiosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sudobio.com
- group: company
  title: ''
  type: About
  url: https://sudobio.com/about/
- group: other
  title: ''
  type: Leadership
  url: https://sudobio.com/about/team/
- group: company
  title: ''
  type: Newsroom
  url: https://sudobio.com/news/
- group: company
  title: ''
  type: Careers
  url: https://sudobio.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://sudobio.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sudobio.com/privacy-notice/
created: '2026-12-22'
description: Sudo Biosciences, Inc. (Sudo Bio) is a clinical-stage biotechnology company developing first- and best-in-class small-molecule medicines for serious neurological and immunological conditions such as multiple sclerosis and other immune-mediated inflammatory diseases. Its lead work focuses on next-generation, highly differentiated allosteric TYK2 inhibitors, including the brain-penetrant SUDO-550, which reported positive Phase 1 results in October 2025. The company publishes a corporate website with pipeline, science, team and news pages; no public developer API, documentation or developer portal was found on its site.
layout: provider
modified: '2026-12-24'
name: Sudo Biosciences
nav: Providers
network: true
overview: Sudo Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Pharmaceuticals, and Neurology.
random_paper: 2
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sudo Biosciences Domain Security
  slug: sudobiosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sudobiosciences
tags:
- Company
- Biotechnology
- Drug Discovery
- Pharmaceuticals
- Neurology
- Immunology
- Life Sciences
website: https://sudobio.com
---
