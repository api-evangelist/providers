---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/silimate/packages/silimate-packages.yml
  title: ''
  type: SDKs
  url: packages/silimate-packages.yml
- group: build
  href: https://artifacts.apis.io/silimate/packages/silimate-packages.yml
  title: ''
  type: Packages
  url: packages/silimate-packages.yml
- group: other
  href: https://artifacts.apis.io/silimate/hosts/silimate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/silimate-hosts.yml
- group: auth
  href: https://artifacts.apis.io/silimate/security/silimate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silimate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silimate.com
- group: company
  title: ''
  type: Blog
  url: https://www.silimate.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silimate.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.silimate.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silimate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silimate
- group: operate
  title: ''
  type: Contact
  url: https://www.silimate.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/silimate/jobs
coverage:
  checked: '2026-12-23'
  detail: Silimate licenses self-hostable chip-design agents and its only documentation and changelog host, docs.silimate.com, answers every path (including /llms.txt, /openapi.json and /mcp) with an nginx HTTP Basic 401, while www.silimate.com carries no API, pricing or legal pages.
  evidence:
  - status: 401
    url: https://docs.silimate.com/
  - status: 401
    url: https://docs.silimate.com/changelog
  - status: 401
    url: https://docs.silimate.com/openapi.json
  - status: 200
    url: https://www.silimate.com/
  - status: 404
    url: https://www.silimate.com/pricing
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Silimate, Inc. is a Mountain View, California chip-design software company (Y Combinator backed, founded 2023) building AI-native tools and always-on autonomous agents for frontend digital chip design and debug, helping RTL teams converge on power, performance and area (PPA) targets and resolve functional bugs faster. Silimate is licensed to enterprise and startup chip teams and can be self-hosted on-prem; its product documentation and changelog at docs.silimate.com are restricted to customers, and it publishes no public API. The company also contributes to open-source EDA projects such as Yosys and OpenSTA.
image: https://framerusercontent.com/images/mWTSrRGL6lMpbvsvITpRqFKm9U.png
layout: provider
modified: '2026-12-23'
name: Silimate
nav: Providers
network: true
overview: 'Silimate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Chip Design, EDA, and Artificial Intelligence.


  Silimate''s developer surface includes engineering blog, documentation, changelog, and 9 more developer resources.'
plans:
- name: Silimate Plans Pricing
  plan_count: 0
  slug: silimate-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Silimate Rate Limits
  slug: silimate-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.21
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silimate Domain Security
  slug: silimate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: silimate
tags:
- Company
- Semiconductors
- Chip Design
- EDA
- Artificial Intelligence
- AI Agents
- Hardware
website: https://www.silimate.com
---
