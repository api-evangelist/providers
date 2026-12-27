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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Loreboard Agentic Access
  operation_count: 4
  slug: loreboard-ink-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://loreboard.ink/
  baseurl_source: declared
  description: The Data API from Loreboard — 4 operation(s) for data.
  name: Loreboard Data API
  slug: loreboard-ink-data-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/loreboard-ink/agentic-access/loreboard-ink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loreboard-ink-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loreboard-ink/rules/loreboard-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/loreboard-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/loreboard-ink/json-ld/loreboard-ink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loreboard-ink-context.jsonld
- group: design
  href: https://artifacts.apis.io/loreboard-ink/vocabulary/loreboard-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loreboard-ink-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loreboard-ink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loreboard-ink/data-model/loreboard-ink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loreboard-ink-data-model.yml
- group: design
  href: https://artifacts.apis.io/loreboard-ink/errors/loreboard-ink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loreboard-ink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loreboard-ink/conformance/loreboard-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loreboard-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loreboard-ink/llms/loreboard-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loreboard-ink-llms.txt
- group: agent
  href: https://artifacts.apis.io/loreboard-ink/well-known/loreboard-ink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loreboard-ink-well-known.yml
- group: other
  href: https://artifacts.apis.io/loreboard-ink/hosts/loreboard-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loreboard-ink-hosts.yml
- group: other
  href: https://artifacts.apis.io/loreboard-ink/vendors/loreboard-ink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loreboard-ink-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://loreboard.ink/collections/lorcana-getting-started-and-official-play-products
- group: auth
  href: https://artifacts.apis.io/loreboard-ink/security/loreboard-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loreboard-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loreboard.ink/
- group: docs
  title: ''
  type: Documentation
  url: https://loreboard.ink/guides
- group: operate
  title: ''
  type: Support
  url: https://loreboard.ink/help
- group: company
  title: ''
  type: About
  url: https://loreboard.ink/about
- group: operate
  title: ''
  type: Contact
  url: https://loreboard.ink/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loreboard.ink/data-terms
created: '2026-11-17'
description: Loreboard is a community‑driven directory of Lorcana resources, offering organized listings of tools, deck‑builders, price trackers, event guides, and collector utilities. The site aggregates verified third‑party services, provides editorial policies, and helps players discover places to play, buy cards, and improve their game. It also hosts guides on deck building, collection tracking, and tournament preparation, serving both newcomers and competitive players.
image: https://loreboard.ink/opengraph-image-field-guide.png
json_schemas:
- name: PublicResource
  property_count: 29
  slug: loreboard-ink-public-resource
jsonld:
- class_count: 1
  name: Loreboard Ink Context
  property_count: 29
  slug: loreboard-ink-context
layout: provider
modified: '2026-11-17'
name: Loreboard
nav: Providers
network: true
overview: 'Loreboard publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Data API. Tagged areas include Community, Gaming, Directory, Lorcana, and Resources.


  The Loreboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loreboard''s developer surface includes getting-started guide, documentation, support, and 17 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Loreboard API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: loreboard-ink-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 33.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/loreboard-ink/loreboard-ink-2026-12-08T225327.png
security:
- kind: domain-security
  name: Loreboard Domain Security
  slug: loreboard-ink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-resources
  slug: loreboard-ink-searchResources
  url: https://artifacts.apis.io/loreboard-ink/skills/loreboard-ink-searchResources.md
slug: loreboard-ink
tags:
- Community
- Gaming
- Directory
- Lorcana
- Resources
website: https://loreboard.ink/
---
