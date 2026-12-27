---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to the VAST Management Server (VMS) for cluster administration and data operations.
  name: VAST Cluster API
  slug: vast-cluster-api
- description: VAST Data API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: VAST Data API
  slug: vast-data-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/vast-data/rules/vast-data-rules.yml
  title: ''
  type: Spectral
  url: rules/vast-data-rules.yml
- group: design
  href: https://artifacts.apis.io/vast-data/json-ld/vast-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vast-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/vast-data/vocabulary/vast-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vast-data-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vast-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vast-data/data-model/vast-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vast-data-data-model.yml
- group: build
  href: https://artifacts.apis.io/vast-data/cli/vast-data-cli.yml
  title: ''
  type: CLI
  url: cli/vast-data-cli.yml
- group: operate
  href: https://artifacts.apis.io/vast-data/changelog/vast-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vast-data-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vast-data/authentication/vast-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vast-data-authentication.yml
- group: design
  href: https://artifacts.apis.io/vast-data/conformance/vast-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vast-data-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vast-data/llms/vast-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vast-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/vast-data/well-known/vast-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vast-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/vast-data/hosts/vast-data-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vast-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/vast-data/vendors/vast-data-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vast-data-vendors.yml
- group: build
  href: https://artifacts.apis.io/vast-data/packages/vast-data-packages.yml
  title: ''
  type: SDKs
  url: packages/vast-data-packages.yml
- group: build
  href: https://artifacts.apis.io/vast-data/packages/vast-data-packages.yml
  title: ''
  type: Packages
  url: packages/vast-data-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vastdata.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.vastdata.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.vastdata.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vastdata.com/platform/developers
- group: company
  title: ''
  type: Blog
  url: https://www.vastdata.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vastdata.com/api-5-5/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vastdata.com/docs/your-vast-customer-quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vastdata.com/
- group: auth
  href: https://artifacts.apis.io/vast-data/security/vast-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vast-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vastdata.com
created: '2026-12-25'
description: VAST Data provides a high‑performance, AI‑optimized data platform that unifies storage, compute, and database services. Their VAST AI Operating System powers enterprise‑scale analytics, machine‑learning, and real‑time data pipelines, delivering low‑latency access to petabyte‑scale datasets across cloud and on‑prem environments. The company emphasizes security, scalability, and integration with major AI frameworks, serving industries such as finance, healthcare, and media.
image: https://cdn.prod.website-files.com/6a884fcbb3a4a0ea8daf7abe/6ac3f23dd9034ff0024048cd_ai-os.jpg
json_schemas:
- name: PostApitokensResponse
  property_count: 1
  slug: vast-data-post-apitokens-response
jsonld:
- class_count: 1
  name: Vast Data Context
  property_count: 1
  slug: vast-data-context
layout: provider
modified: '2026-12-25'
name: VAST Data
nav: Providers
network: true
overview: 'VAST Data is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Operating System, Data Storage, Database, Cloud, and Enterprise AI.


  The VAST Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VAST Data''s developer surface includes CLI, changelog, authentication, support, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: VAST Data API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: vast-data-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 35.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 78.4
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VAST Data Authentication
  slug: vast-data-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: VAST Data Domain Security
  slug: vast-data-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vast-data
tags:
- AI Operating System
- Data Storage
- Database
- Cloud
- Enterprise AI
- High Performance Computing
- Developer Platform
website: https://www.vastdata.com
---
