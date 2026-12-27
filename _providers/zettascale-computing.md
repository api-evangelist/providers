---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/zettascale-computing/plans/zettascale-computing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zettascale-computing-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zettascale-computing/hosts/zettascale-computing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zettascale-computing-hosts.yml
- group: other
  href: https://artifacts.apis.io/zettascale-computing/vendors/zettascale-computing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zettascale-computing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zettascale-computing/security/zettascale-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zettascale-computing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zscc.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thezettascale
- group: other
  title: ''
  type: Leadership
  url: https://zscc.ai/team
- group: company
  title: ''
  type: Blog
  url: https://zscc.ai/posts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zscc.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zscc.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://zscc.ai/grasshopper
- group: company
  title: ''
  type: Careers
  url: https://zscc.ai/careers
- group: other
  title: ''
  type: X
  url: https://x.com/zettascale
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zettascale-computing-corp
- group: other
  title: ''
  type: Email
  url: mailto:contact@zscc.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zscc.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: zscc.ai sells the XPU Grasshopper PCIe developer kit and only promises future "early API and SSH access to the cluster" for pre-order customers; no API docs, spec, llms.txt or SDK repository is published (the thezettascale GitHub org holds only the KAEM research model).
  evidence:
  - status: 200
    url: https://zscc.ai/grasshopper
  - status: 404
    url: https://zscc.ai/docs
  - status: 404
    url: https://zscc.ai/llms.txt
  - status: 200
    url: https://github.com/thezettascale
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zettascale Computing (Zettascale Computing Corp., a DBA of Exa Laboratories, Inc.) is a San Francisco, Y Combinator-backed chip company building the XPU, a reconfigurable 'polymorphic' processor for AI inference and recursively self-improving AI workloads. Its first product, the XPU Grasshopper developer kit, puts four compute tiles on a PCIe card built from two AMD KU040 FPGAs, programmable in Python or C through an SDK whose runtime, driver and libxpu are described as open source; it is opened on Linux as a device file. The company is also designing custom silicon for Monolith, a supercomputer meant to be programmed as one chip. A hosted XPU cluster with early API and SSH access is planned for pre-order customers, but no public web API, API documentation or machine-readable contract is published yet.
image: https://zscc.ai/opengraph-image?b41711f66427e157
layout: provider
modified: '2026-12-24'
name: Zettascale Computing
nav: Providers
network: true
overview: 'Zettascale Computing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semiconductors, Hardware, and Inference.


  Zettascale Computing''s developer surface includes engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Zettascale Computing Plans Pricing
  plan_count: 2
  slug: zettascale-computing-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zettascale Computing Domain Security
  slug: zettascale-computing-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zettascale-computing
tags:
- Company
- Artificial Intelligence
- Semiconductors
- Hardware
- Inference
- Supercomputing
- FPGA
website: https://zscc.ai
---
