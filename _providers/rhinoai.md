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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/rhinoai/changelog/rhinoai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rhinoai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/rhinoai/llms/rhinoai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhinoai-llms.txt
- group: agent
  href: https://artifacts.apis.io/rhinoai/well-known/rhinoai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rhinoai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rhinoai/hosts/rhinoai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rhinoai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rhinoai/vendors/rhinoai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rhinoai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.rhino.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.rhino.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.rhino.ai/getting-started#main-content
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/rhinoai/security/rhinoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhinoai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rhino.ai/
coverage:
  checked: '2026-12-20'
  detail: Support site provides HTML docs but no machine-readable API specification was found.
  evidence:
  - status: 200
    url: https://support.rhino.ai/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: 'Rhino.ai is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://static.wixstatic.com/media/985cc1_98afbd70c9474ec9a64172b57f60444e%7Emv2.png/v1/fit/w_2500,h_1330,al_c/985cc1_98afbd70c9474ec9a64172b57f60444e%7Emv2.png
layout: provider
modified: '2026-12-20'
name: Rhino.ai
nav: Providers
network: true
overview: 'Rhino.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Rhino.ai''s developer surface includes changelog, support, engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rhino.ai Domain Security
  slug: rhinoai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rhinoai
tags:
- Company
website: https://www.rhino.ai/
---
