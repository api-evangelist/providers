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
  href: https://artifacts.apis.io/roguewave-com/hosts/roguewave-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roguewave-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roguewave-com/vendors/roguewave-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/roguewave-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.perforce.com/
- group: operate
  title: ''
  type: Support
  url: https://www.perforce.com/support/eol-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perforce.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.perforce.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.perforce.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.perforce.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RogueWave
- group: auth
  href: https://artifacts.apis.io/roguewave-com/security/roguewave-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roguewave-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.roguewave.com
coverage:
  checked: '2026-12-23'
  detail: Every roguewave.com host 301-redirects to www.perforce.com, whose own press release announces the 2019 acquisition of Rogue Wave Software, so no Rogue Wave-operated docs, contract or developer portal remains (the RogueWave GitHub org holds zero public repositories).
  evidence:
  - status: 200
    url: http://www.roguewave.com
  - status: 200
    url: https://www.roguewave.com/
  - status: 200
    url: https://www.perforce.com/press-releases/clearlake-capital-backed-perforce-software-acquire-rogue-wave-software
  - status: 200
    url: https://api.github.com/orgs/RogueWave
  reason: defunct
  state: none
created: '2026-12-23'
description: Rogue Wave Software is now part of Perforce Software. It provides enterprise DevOps tools that enable organizations to manage code, version control, IP lifecycle, testing, data protection, and infrastructure automation across on‑prem and cloud environments. Its products serve development and operations teams in industries such as automotive, game development, financial services, and semiconductor.
layout: provider
modified: '2026-12-23'
name: Rogue Wave Software
nav: Providers
network: true
overview: 'Rogue Wave Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Code Analysis, Embedded Analytics, and Acquired.


  Rogue Wave Software''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.99
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rogue Wave Software Domain Security
  slug: roguewave-com-domain-security
  summary_line: DMARC
slug: roguewave-com
tags:
- Company
- Developer Tools
- Code Analysis
- Embedded Analytics
- Acquired
website: http://www.roguewave.com
---
