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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/greenlight-biosciences/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/greenlight-biosciences/hosts/greenlight-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenlight-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenlight-biosciences/vendors/greenlight-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenlight-biosciences-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://greenlightbiosciences.com/team
- group: auth
  href: https://artifacts.apis.io/greenlight-biosciences/security/greenlight-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenlight-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenlightbiosciences.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greenlightbiosciences.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greenlightbiosciences.com/terms-and-conditions
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://greenlightbiosciences.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GreenLight Biosciences is a public benefit corporation developing RNA‑based solutions for sustainable agriculture and environmental challenges. Their platform creates high‑quality, affordable RNA molecules to protect crops, control pests such as the Colorado potato beetle and Varroa mites, and reduce reliance on chemical pesticides. The company focuses on innovative, eco‑friendly products that aim to improve food security while minimizing ecological impact.
layout: provider
modified: '2026-12-02'
name: GreenLight Biosciences
nav: Providers
network: true
overview: GreenLight Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, RNA, Sustainable Agriculture, and Environmental Tech.
random_paper: 29
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenlight-biosciences/greenlight-biosciences-2026-12-08T213234.png
security:
- kind: domain-security
  name: GreenLight Biosciences Domain Security
  slug: greenlight-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greenlight-biosciences
tags:
- Company
- Biotechnology
- RNA
- Sustainable Agriculture
- Environmental Tech
website: https://greenlightbiosciences.com
---
