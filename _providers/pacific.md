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
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pacificmachines.com/privacy
- group: commercial
  href: https://artifacts.apis.io/pacific/plans/pacific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pacific-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pacific/llms/pacific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pacific-llms.txt
- group: other
  href: https://artifacts.apis.io/pacific/hosts/pacific-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pacific-hosts.yml
- group: other
  href: https://artifacts.apis.io/pacific/vendors/pacific-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pacific-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pacificmachines.com/security
- group: auth
  href: https://artifacts.apis.io/pacific/security/pacific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pacificmachines.com
- group: docs
  title: ''
  type: Documentation
  url: https://pacificmachines.com/guides
- group: company
  title: ''
  type: Newsroom
  url: https://pacificmachines.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pacificmachines.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pacificmachines.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://pacificmachines.com/compute
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pacific-compute
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pacificmachines
- group: company
  title: ''
  type: Careers
  url: https://pacificmachines.com/careers
coverage:
  checked: '2026-12-23'
  detail: Pacific sells and rents GPU data-center pods and bare-metal clusters through a web catalog and sales calls, with SSH access to rented hosts; its site, llms.txt index and empty GitHub org publish no API, SDK, MCP server or developer docs.
  evidence:
  - status: 200
    url: https://pacificmachines.com/llms.txt
  - status: 200
    url: https://pacificmachines.com/compute
  - status: 200
    url: https://github.com/pacificmachines
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pacific manufactures self‑contained, portable AI data center pods and offers related services such as GPU rental, managed clusters, and colocation. It sells complete pods to selected partners and provides compute capacity to AI labs, governments, and defense customers. The company also builds factories to mass‑produce these pods and related supply‑chain components.
layout: provider
modified: '2026-12-23'
name: Pacific
nav: Providers
network: true
overview: 'Pacific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Center, AI Compute, Portable Pods, Government, and Defense.


  Pacific''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: Pacific Plans Pricing
  plan_count: 6
  slug: pacific-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 13.3
      score: 20.0
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pacific Domain Security
  slug: pacific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pacific
tags:
- Data Center
- AI Compute
- Portable Pods
- Government
- Defense
- Colocation
website: https://pacificmachines.com
---
