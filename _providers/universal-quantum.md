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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/universal-quantum/hosts/universal-quantum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/universal-quantum-hosts.yml
- group: other
  href: https://artifacts.apis.io/universal-quantum/vendors/universal-quantum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/universal-quantum-vendors.yml
- group: auth
  href: https://artifacts.apis.io/universal-quantum/security/universal-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universal-quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://universalquantum.com/
- group: company
  title: ''
  type: Blog
  url: https://universalquantum.com/knowledge-hub/news-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://universalquantum.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://universalquantum.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/universal-quantum
- group: company
  title: ''
  type: Twitter
  url: https://x.com/universalquant
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://universalquantum.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Universal Quantum's site (universalquantum.com) presents trapped-ion quantum hardware, papers and news only; no API, SDK, docs host, llms.txt or contract was found, and api.universalquantum.com served no discovery document.
  evidence:
  - status: 200
    url: https://universalquantum.com/
  - status: 200
    url: https://universalquantum.com/our-tech-stack
  - status: 200
    url: https://universalquantum.com/knowledge-hub/technical-resources
  - status: 404
    url: https://universalquantum.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Universal Quantum Ltd is a UK quantum computing company, founded by University of Sussex professors Sebastian Weidt and Winfried Hensinger and based in Haywards Heath, building utility-scale trapped-ion quantum computers. Its integrated Quantum Processing Unit (iQPU) combines trapped-ion qubits with on-chip classical control, linked between modules by UQConnect electric-field transfer and operated with UQLogic microwave control. The company publishes academic papers and technical resources but no public API, SDK or developer program; it was surfaced via DCVC's portfolio.
image: https://universalquantum.com/sites/default/files/favicon_0.png
layout: provider
modified: '2026-12-24'
name: Universal Quantum
nav: Providers
network: true
overview: 'Universal Quantum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Hardware, Trapped Ion, and Deep Tech.


  Universal Quantum''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Universal Quantum Plans Pricing
  plan_count: 0
  slug: universal-quantum-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.16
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Universal Quantum Domain Security
  slug: universal-quantum-domain-security
  summary_line: TLSv1.3 · DMARC
slug: universal-quantum
tags:
- Company
- Quantum Computing
- Hardware
- Trapped Ion
- Deep Tech
- United Kingdom
website: https://universalquantum.com/
---
