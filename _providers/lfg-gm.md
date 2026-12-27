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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.lfg.gm
  baseurl_source: declared
  description: 'LFG Alarm API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LFG Alarm API
  slug: lfg-gm-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/lfg-gm/rules/lfg-gm-rules.yml
  title: ''
  type: Spectral
  url: rules/lfg-gm-rules.yml
- group: design
  href: https://artifacts.apis.io/lfg-gm/vocabulary/lfg-gm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lfg-gm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lfg-gm/conformance/lfg-gm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lfg-gm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lfg-gm/llms/lfg-gm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lfg-gm-llms.txt
- group: agent
  href: https://artifacts.apis.io/lfg-gm/well-known/lfg-gm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lfg-gm-well-known.yml
- group: other
  href: https://artifacts.apis.io/lfg-gm/hosts/lfg-gm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lfg-gm-hosts.yml
- group: other
  href: https://artifacts.apis.io/lfg-gm/vendors/lfg-gm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lfg-gm-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://lfg.gm/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lfg-gm
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lfg.gm/developers
- group: auth
  href: https://artifacts.apis.io/lfg-gm/security/lfg-gm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lfg-gm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lfg.gm/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lfg-gm/lfg-alarm-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lfg.gm/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lfg.gm/.well-known/skills/index.json
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.lfg.gm/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LFG Alarm is a smart, social alarm clock that helps users set intentions, remember important moments, and stay motivated throughout the day. It offers features like intent‑based alarms, daily drops, and integration with mobile platforms to keep life organized and engaging.
image: https://lfg.gm/opengraph-image.png?opengraph-image.1uvldv55zghu7.png
layout: provider
modified: '2026-11-15'
name: LFG Alarm
nav: Providers
network: true
overview: 'LFG Alarm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alarm, Social, Productivity, and Mobile.


  The LFG Alarm catalog on APIs.io includes 1 Spectral governance ruleset.


  LFG Alarm''s developer surface includes support and 14 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: LFG Alarm API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: lfg-gm-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 20.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lfg-gm/lfg-gm-2026-12-08T224533.png
security:
- kind: domain-security
  name: LFG Alarm Domain Security
  slug: lfg-gm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lfg-gm
tags:
- Company
- Alarm
- Social
- Productivity
- Mobile
website: https://lfg.gm/
---
