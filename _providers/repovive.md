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
  href: https://artifacts.apis.io/repovive/hosts/repovive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repovive-hosts.yml
- group: other
  href: https://artifacts.apis.io/repovive/vendors/repovive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repovive-vendors.yml
- group: auth
  href: https://artifacts.apis.io/repovive/security/repovive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repovive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://research.repovive.com
- group: operate
  title: ''
  type: Community
  url: https://repovive.com
- group: company
  title: ''
  type: Blog
  url: https://repovive.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/repovive
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/repovive
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@repovive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/repoviveinc/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ebMHFSTCwE
coverage:
  checked: '2026-12-23'
  detail: Repovive sells formal-verification data and environments to AI labs under contract and runs a consumer contest site at repovive.com whose /api path is robots-disallowed internal plumbing; neither site links docs, a contract or a developer program, and its GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://research.repovive.com
  - status: 200
    url: https://repovive.com
  - status: 200
    url: https://repovive.com/robots.txt
  - status: 404
    url: https://research.repovive.com/llms.txt
  - status: 200
    url: https://github.com/repovive
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Repovive is a San Francisco formal-verification company (Y Combinator, Fall 2026) that works with AI labs to improve formal verification capabilities through expert data and formalization environments, building toward a system that finds proofs that can be formally verified. It also runs repovive.com, a public math and competitive-programming community with contests, problems, roadmaps, ratings and a code arena. It publishes no public developer API.
image: https://research.repovive.com/assets/og-home.png
layout: provider
modified: '2026-12-23'
name: Repovive
nav: Providers
network: true
overview: 'Repovive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Formal Verification, Artificial Intelligence, Data Science, and Competitive Programming.


  Repovive''s developer surface includes engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Repovive Domain Security
  slug: repovive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: repovive
tags:
- Company
- Formal Verification
- Artificial Intelligence
- Data Science
- Competitive Programming
- Mathematics
- B2B
website: https://research.repovive.com
---
