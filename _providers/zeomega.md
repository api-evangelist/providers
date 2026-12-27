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
  href: https://artifacts.apis.io/zeomega/llms/zeomega-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeomega-llms.txt
- group: auth
  href: https://artifacts.apis.io/zeomega/well-known/zeomega-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zeomega-support-security.txt
- group: agent
  href: https://artifacts.apis.io/zeomega/well-known/zeomega-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeomega-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeomega/hosts/zeomega-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeomega-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeomega/vendors/zeomega-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zeomega-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeomega.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.zeomega.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/zeomega/security/zeomega-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeomega-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeomega.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.zeomega.com
  - status: 403
    url: https://equityzen.com/company/zeomega
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: ZeOmega is a privately held healthcare technology company founded in 2001 and headquartered in Plano, Texas. It provides an integrated platform for payer care management, population health, risk adjustment, and AI‑driven prior authorization through its Jiva suite. ZeOmega serves health plans, health systems, Medicare, Medicaid, ACOs, and other risk‑bearing organizations, offering solutions such as care management, utilization management, social care integration, and SDOH analytics. Recognized by Gartner, KLAS, and IDC, the company emphasizes data‑driven outcomes and AI accreditation, aiming to improve quality while lowering costs for its clients.
image: https://cdn.prod.website-files.com/63515b3a87c9233c7bab5799/63e2b5adbe93906a1bb9dc67_zeomega-open-graph.jpg
layout: provider
modified: '2026-12-25'
name: Zeomega
nav: Providers
network: true
overview: 'Zeomega is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Care Management, Population Health, Benefits Administration, Health Plans, and Health Systems.


  Zeomega''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 8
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
    discoverability: 66.1
    operational_transparency: 9.5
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zeomega Domain Security
  slug: zeomega-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zeomega
tags:
- Care Management
- Population Health
- Benefits Administration
- Health Plans
- Health Systems
- Medicare
- Medicaid
- ACO
website: https://www.zeomega.com
---
