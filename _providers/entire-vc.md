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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Entire VC Agentic Access
  operation_count: 9
  slug: entire-vc-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.entire.vc
  baseurl_source: declared
  description: The Check Store API from Entire VC — 1 operation(s) for check store.
  name: Entire VC Check Store API
  slug: entire-vc-check-store-api
- baseURL: https://api.entire.vc
  baseurl_source: declared
  description: The D API from Entire VC — 4 operation(s) for d.
  name: Entire VC D API
  slug: entire-vc-d-api
- baseURL: https://api.entire.vc
  baseurl_source: declared
  description: The Doc API from Entire VC — 2 operation(s) for doc.
  name: Entire VC Doc API
  slug: entire-vc-doc-api
- baseURL: https://api.entire.vc
  baseurl_source: declared
  description: The Ready API from Entire VC — 1 operation(s) for ready.
  name: Entire VC Ready API
  slug: entire-vc-ready-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/entire-vc/agentic-access/entire-vc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entire-vc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/entire-vc/rules/entire-vc-rules.yml
  title: ''
  type: Spectral
  url: rules/entire-vc-rules.yml
- group: design
  href: https://artifacts.apis.io/entire-vc/json-ld/entire-vc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entire-vc-context.jsonld
- group: design
  href: https://artifacts.apis.io/entire-vc/vocabulary/entire-vc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entire-vc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/entire-vc/data-model/entire-vc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entire-vc-data-model.yml
- group: design
  href: https://artifacts.apis.io/entire-vc/errors/entire-vc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entire-vc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entire-vc/conformance/entire-vc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entire-vc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entire-vc/llms/entire-vc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entire-vc-llms.txt
- group: other
  href: https://artifacts.apis.io/entire-vc/hosts/entire-vc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entire-vc-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entire.vc/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entire.vc/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entire-vc
- group: company
  title: ''
  type: Blog
  url: https://entire.vc/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.entire.vc/
- group: auth
  href: https://artifacts.apis.io/entire-vc/authentication/entire-vc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entire-vc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/entire-vc/security/entire-vc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entire-vc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entire.vc/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entire-vc/evc-team-relay-openclaw-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entire-vc/evc-mesh-openclaw-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entire-vc/evc-spark-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entire-vc/bb-plugin-evc-mesh
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entire-vc/bb-plugin-team-relay
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entire-vc/evc-mesh-mcp
created: '2026-11-06'
description: Entire VC provides an AI‑native toolbox and community for builders, offering open‑source tools such as Obsidian collaboration, bidirectional sync, and agent‑native task management. The platform fosters collaboration among human and AI teams to ship products together.
image: https://entire.vc/og-home.webp
json_schemas:
- name: AuthDocRequest
  property_count: 1
  slug: entire-vc-auth-doc-request
- name: ClientToken
  property_count: 1
  slug: entire-vc-client-token
- name: DocumentVersionResponse
  property_count: 1
  slug: entire-vc-document-version-response
jsonld:
- class_count: 4
  name: Entire Vc Context
  property_count: 4
  slug: entire-vc-context
layout: provider
modified: '2026-11-06'
name: Entire VC
nav: Providers
network: true
overview: 'Entire VC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Check Store API, D API, Doc API, and 1 more. Tagged areas include AI toolbox, Task Management, Collaboration, Open Source, and Community.


  The Entire VC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Entire VC''s developer surface includes engineering blog, documentation, authentication, and 20 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Entire VC API Rules
  rule_count: 35
  severity_counts:
    error: 29
    hint: 0
    info: 3
    warn: 3
  slug: entire-vc-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.4
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Entire VC Authentication
  slug: entire-vc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Entire VC Domain Security
  slug: entire-vc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entire-vc
tags:
- AI toolbox
- Task Management
- Collaboration
- Open Source
- Community
- Workflow catalog
website: https://entire.vc/
---
