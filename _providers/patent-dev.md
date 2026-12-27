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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Patent Connector Agentic Access
  operation_count: 59
  slug: patent-dev-agentic-access
  summary_line: 59 operations · 10 acting
api_count: 1
apis:
- baseURL: https://patent.dev/v1
  baseurl_source: declared
  description: The tools API from Patent Connector — 59 operation(s) for tools.
  name: Patent Connector Tools API
  slug: patent-dev-tools-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/patent-dev/agentic-access/patent-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patent-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/patent-dev/rules/patent-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/patent-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/patent-dev/json-ld/patent-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patent-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/patent-dev/vocabulary/patent-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patent-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/patent-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/patent-dev/data-model/patent-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patent-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/patent-dev/errors/patent-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patent-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/patent-dev/conformance/patent-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patent-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patent-dev/well-known/patent-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patent-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/patent-dev/hosts/patent-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patent-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/patent-dev/vendors/patent-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patent-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/patent-dev/authentication/patent-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patent-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/patent-dev/security/patent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patent-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patent.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://patent.dev/about/
- group: docs
  title: ''
  type: APIReference
  url: https://patent.dev/patent-connector/
- group: start
  title: ''
  type: GettingStarted
  url: https://patent.dev/patent-connector-cli/
- group: operate
  title: ''
  type: Support
  url: https://patent.dev/imprint/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patent.dev/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/patent-dev
created: '2026-11-20'
description: Patent Connector provides an advanced MCP server and CLI for accessing patent, trademark, and design data directly from official offices. It offers comprehensive coverage, including USPTO trademark decisions and office actions since 2001, with regular updates and a focus on privacy and GDPR compliance. The service is operated by Funktionslust GmbH in Munich, Germany, and integrates with AI assistants like Claude and ChatGPT.
image: https://patent.dev/content/images/2024/11/patent_small.dev.jpg
jsonld:
- class_count: 1
  name: Patent Dev Context
  property_count: 1
  slug: patent-dev-context
layout: provider
modified: '2026-11-20'
name: Patent Connector
nav: Providers
network: true
overview: 'Patent Connector publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Patents, Trademarks, Design, and CLI.


  The Patent Connector catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Patent Connector''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 15 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Patent Connector API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: patent-dev-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 45.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Patent Connector Authentication
  slug: patent-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Patent Connector Domain Security
  slug: patent-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: patent-dev-get-full-patent-details
  slug: patent-dev-get-full-patent-details
  url: https://artifacts.apis.io/patent-dev/skills/patent-dev-get-full-patent-details.md
slug: patent-dev
tags:
- Patents
- Trademarks
- Design
- CLI
website: https://patent.dev/
---
