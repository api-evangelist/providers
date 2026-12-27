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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/topos/hosts/topos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topos-hosts.yml
- group: other
  href: https://artifacts.apis.io/topos/vendors/topos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/topos/security/topos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toposlab.com
- group: company
  title: ''
  type: Blog
  url: https://toposlab.com/blog/
coverage:
  checked: '2026-12-24'
  detail: toposlab.com (site branded Swarmageddon) offers only Home, a Monad request-access research-beta form, a Blog and a contact email, with no API docs, llms.txt, robots or sitemap (all 404) and no package on npm or PyPI; the ToposLab GitHub org is an unrelated Beijing/Shanghai social-app company.
  evidence:
  - status: 200
    url: https://toposlab.com/
  - status: 200
    url: https://toposlab.com/monad/
  - status: 404
    url: https://toposlab.com/llms.txt
  - status: 404
    url: https://toposlab.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Topos is a Y Combinator (Fall 2026) applied AI lab, presenting its site under the Swarmageddon name, that builds agent swarms in pursuit of emergent superintelligence. Its first product, Monad, is a swarm harness for coordinating thousands of agents on a single research task, currently offered as a research beta to a small group of researchers by request. Topos publishes no public API, developer documentation or SDKs.
layout: provider
modified: '2026-12-24'
name: Topos
nav: Providers
network: true
overview: 'Topos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Multi-Agent Systems, and Research.


  Topos'' developer surface includes engineering blog and 4 more developer resources.'
plans:
- name: Topos Plans Pricing
  plan_count: 0
  slug: topos-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Topos Rate Limits
  slug: topos-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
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
  name: Topos Domain Security
  slug: topos-domain-security
  summary_line: TLSv1.3
slug: topos
tags:
- Company
- Artificial Intelligence
- AI Agents
- Multi-Agent Systems
- Research
- Y Combinator
website: https://www.toposlab.com
---
