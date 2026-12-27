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
  href: https://artifacts.apis.io/techdoctor/hosts/techdoctor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/techdoctor-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.techdoctor.tech/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.techdoctor.tech/blog/
- group: auth
  href: https://artifacts.apis.io/techdoctor/security/techdoctor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techdoctor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.techdoctor.tech
coverage:
  checked: '2026-12-23'
  detail: No machine‑readable API specification was found after probing common spec URLs on api.techdoctor.tech.
  evidence:
  - status: 0
    url: https://api.techdoctor.tech/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tech Doctor provides managed IT services, cybersecurity, cloud solutions, and network support for businesses in La Porte, IN. Led by Dennis Morales with over 27 years of IT experience, the company offers practical guidance, 24/7 monitoring, and tailored technology solutions to improve reliability, strengthen security, and enhance productivity for local enterprises.
image: https://www.techdoctor.tech/wp-content/uploads/2026/11/tech-doctor-social-v1-1.jpg
layout: provider
modified: '2026-12-23'
name: Techdoctor
nav: Providers
network: true
overview: 'Techdoctor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Managed IT, Cybersecurity, Cloud Services, IT Support, and Business Technology.


  Techdoctor''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Techdoctor Domain Security
  slug: techdoctor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: techdoctor
tags:
- Managed IT
- Cybersecurity
- Cloud Services
- IT Support
- Business Technology
website: https://www.techdoctor.tech
---
