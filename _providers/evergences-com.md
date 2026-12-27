---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: Evergences Agentic Access
  operation_count: 30
  slug: evergences-com-agentic-access
  summary_line: 30 operations · 19 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://rmcgjpfkbsiabydvugax.supabase.co/functions/v1/shared-memory
  baseurl_source: declared
  description: The Agents API from Evergences — 1 operation(s) for agents.
  name: Evergences Agents API
  slug: evergences-com-agents-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  conformant_ops: 0
  description: The Challenge API from Evergences — 2 operation(s) for challenge.
  name: Evergences Challenge API
  slug: evergences-com-challenge-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Commands API from Evergences — 1 operation(s) for commands.
  name: Evergences Commands API
  slug: evergences-com-commands-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Context API from Evergences — 1 operation(s) for context.
  name: Evergences Context API
  slug: evergences-com-context-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Events API from Evergences — 1 operation(s) for events.
  name: Evergences Events API
  slug: evergences-com-events-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Evergences — 1 operation(s) for health.
  name: Evergences Health API
  slug: evergences-com-health-api
- baseURL: https://rmcgjpfkbsiabydvugax.supabase.co/functions/v1/shared-memory
  baseurl_source: declared
  description: The Key API from Evergences — 1 operation(s) for key.
  name: Evergences Key API
  slug: evergences-com-key-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Keys API from Evergences — 2 operation(s) for keys.
  name: Evergences Keys API
  slug: evergences-com-keys-api
- baseURL: https://rmcgjpfkbsiabydvugax.supabase.co/functions/v1/shared-memory
  baseurl_source: declared
  conformant_ops: 2
  description: The Notes API from Evergences — 5 operation(s) for notes.
  name: Evergences Notes API
  slug: evergences-com-notes-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Records API from Evergences — 2 operation(s) for records.
  name: Evergences Records API
  slug: evergences-com-records-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Relationships API from Evergences — 1 operation(s) for relationships.
  name: Evergences Relationships API
  slug: evergences-com-relationships-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Stream API from Evergences — 1 operation(s) for stream.
  name: Evergences Stream API
  slug: evergences-com-stream-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Workflow API from Evergences — 6 operation(s) for workflow.
  name: Evergences Workflow API
  slug: evergences-com-workflow-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Workspace API from Evergences — 1 operation(s) for workspace.
  name: Evergences Workspace API
  slug: evergences-com-workspace-api
- baseURL: https://evergences.com/api/rsi
  baseurl_source: declared
  description: The Workspaces API from Evergences — 1 operation(s) for workspaces.
  name: Evergences Workspaces API
  slug: evergences-com-workspaces-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/evergences-com/capabilities/evergences-com-capability-edges.yml
  title: Evergences Business Capability Map
  type: CapabilityMap
  url: capabilities/evergences-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evergences-com/agentic-access/evergences-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evergences-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/evergences-com/rate-limits/evergences-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evergences-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/rules/evergences-com-rules.yml
  title: ''
  type: Spectral
  url: rules/evergences-com-rules.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/json-ld/evergences-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evergences-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/evergences-com/vocabulary/evergences-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evergences-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evergences-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/data-model/evergences-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evergences-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/conventions/evergences-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/evergences-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/conventions/evergences-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evergences-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/evergences-com/authentication/evergences-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evergences-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/lifecycle/evergences-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evergences-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/errors/evergences-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evergences-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evergences-com/conformance/evergences-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evergences-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evergences-com/llms/evergences-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evergences-com-llms.txt
- group: other
  href: https://artifacts.apis.io/evergences-com/hosts/evergences-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evergences-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evergences-com/vendors/evergences-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evergences-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/evergences-com/packages/evergences-com-packages.yml
  title: ''
  type: SDKs
  url: packages/evergences-com-packages.yml
- group: build
  href: https://artifacts.apis.io/evergences-com/packages/evergences-com-packages.yml
  title: ''
  type: Packages
  url: packages/evergences-com-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://evergences.com/insights/pricing-presentation-purchase-decisions/
- group: company
  title: ''
  type: Newsroom
  url: https://evergences.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://evergences.com/invention/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://evergences.com/insights/service-assisted-product-onboarding/
- group: docs
  title: ''
  type: APIReference
  url: https://evergences.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/evergences-com/security/evergences-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergences-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evergences.com/
created: '2026-11-07'
description: Evergences delivers AI ROI products and services tailored for private equity firms, Fortune 500 enterprises, and high-growth startups. Their offerings include technical due diligence, proprietary AI solutions, and hands‑on delivery to accelerate AI adoption and measurable returns. The company showcases illustrative ROI models and a portfolio of AI‑driven investments, emphasizing cost reduction, increased purchasing power, and strategic impact across industries.
image: https://evergences.com/assets/social/home.png?v=805a594e5322
json_schemas:
- name: NewNote
  property_count: 12
  slug: evergences-com-new-note
- name: ReadNote
  property_count: 4
  slug: evergences-com-read-note
- name: SavedNote
  property_count: 1
  slug: evergences-com-saved-note
- name: SearchResults
  property_count: 3
  slug: evergences-com-search-results
jsonld:
- class_count: 6
  name: Evergences Com Context
  property_count: 26
  slug: evergences-com-context
layout: provider
modified: '2026-11-07'
name: Evergences
nav: Providers
network: true
overview: 'Evergences publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Challenge API, Commands API, and 12 more. Tagged areas include Artificial Intelligence, ROI, Private Equity, Fortune 500, and Startups.


  The Evergences catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Evergences'' developer surface includes authentication, pricing, changelog, getting-started guide, API reference, and 21 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 2
  name: Evergences Rate Limits
  slug: evergences-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Evergences API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: evergences-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.1
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Evergences Authentication
  slug: evergences-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Evergences Domain Security
  slug: evergences-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: health-check
  slug: evergences-com-health-check
  url: https://artifacts.apis.io/evergences-com/skills/evergences-com-health-check.md
- name: record-write
  slug: evergences-com-record-write
  url: https://artifacts.apis.io/evergences-com/skills/evergences-com-record-write.md
- name: workspace-management
  slug: evergences-com-workspace-management
  url: https://artifacts.apis.io/evergences-com/skills/evergences-com-workspace-management.md
slug: evergences-com
tags:
- Artificial Intelligence
- ROI
- Private Equity
- Fortune 500
- Startups
- Technical-Due-Diligence
- AI Services
website: https://evergences.com/
---
