---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LRCMux Agentic Access
  operation_count: 5
  slug: lrcmux-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.lrcmux.dev
  baseurl_source: declared
  description: The Compatibility API from LRCMux — 3 operation(s) for compatibility.
  name: LRCMux Compatibility API
  slug: lrcmux-compatibility-api
- baseURL: https://api.lrcmux.dev
  baseurl_source: declared
  description: The Lyrics API from LRCMux — 1 operation(s) for lyrics.
  name: LRCMux Lyrics API
  slug: lrcmux-lyrics-api
- baseURL: https://api.lrcmux.dev
  baseurl_source: declared
  description: The Meta API from LRCMux — 1 operation(s) for meta.
  name: LRCMux Meta API
  slug: lrcmux-meta-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/lrcmux/capabilities/lrcmux-capability-edges.yml
  title: LRCMux Business Capability Map
  type: CapabilityMap
  url: capabilities/lrcmux-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lrcmux/agentic-access/lrcmux-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lrcmux-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lrcmux/rules/lrcmux-rules.yml
  title: ''
  type: Spectral
  url: rules/lrcmux-rules.yml
- group: design
  href: https://artifacts.apis.io/lrcmux/json-ld/lrcmux-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lrcmux-context.jsonld
- group: design
  href: https://artifacts.apis.io/lrcmux/vocabulary/lrcmux-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lrcmux-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lrcmux/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lrcmux/data-model/lrcmux-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lrcmux-data-model.yml
- group: design
  href: https://artifacts.apis.io/lrcmux/errors/lrcmux-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lrcmux-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lrcmux/conformance/lrcmux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lrcmux-conformance.yml
- group: other
  href: https://artifacts.apis.io/lrcmux/hosts/lrcmux-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lrcmux-hosts.yml
- group: other
  href: https://artifacts.apis.io/lrcmux/vendors/lrcmux-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lrcmux-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lrcmux/security/lrcmux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lrcmux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lrcmux.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://lrcmux.dev/docs
- group: other
  title: ''
  type: Source
  url: https://github.com/f1nniboy/lrcmux
- group: operate
  title: ''
  type: Support
  url: https://matrix.to/#/#lrcmux:oss.zone
created: '2026-10-28'
description: LRCMux provides a free synchronized lyrics API that delivers LRC, word‑by‑word, and plain‑text lyrics for any song. Powered by multiple providers, the service requires no API key and offers easy integration for developers building music‑related applications.
image: https://lrcmux.dev/logo.png
json_schemas:
- name: JSONResponse
  property_count: 3
  slug: lrcmux-jsonresponse
- name: KpoeResponse
  property_count: 5
  slug: lrcmux-kpoe-response
- name: LrclibResponse
  property_count: 9
  slug: lrcmux-lrclib-response
- name: StatsOutputBody
  property_count: 3
  slug: lrcmux-stats-output-body
jsonld:
- class_count: 18
  name: Lrcmux Context
  property_count: 51
  slug: lrcmux-context
layout: provider
modified: '2026-10-28'
name: LRCMux
nav: Providers
network: true
overview: 'LRCMux publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Compatibility API, Lyrics API, and Meta API. Tagged areas include Lyrics, Music, Free, and No Auth.


  The LRCMux catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LRCMux''s developer surface includes documentation, support, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: LRCMux API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: lrcmux-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 19.7
    contract_quality: 62.8
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lrcmux/lrcmux-2026-11-03T135101.png
security:
- kind: domain-security
  name: LRCMux Domain Security
  slug: lrcmux-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: get-lyrics
  slug: lrcmux-get-lyrics
  url: https://artifacts.apis.io/lrcmux/skills/lrcmux-get-lyrics.md
slug: lrcmux
tags:
- Lyrics
- Music
- Free
- No Auth
website: https://lrcmux.dev/
---
