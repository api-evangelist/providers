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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Source Library API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Source Library API
  slug: sourcelibrary-org-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/sourcelibrary-org/rules/sourcelibrary-org-rules.yml
  title: ''
  type: Spectral
  url: rules/sourcelibrary-org-rules.yml
- group: design
  href: https://artifacts.apis.io/sourcelibrary-org/json-ld/sourcelibrary-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sourcelibrary-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/sourcelibrary-org/vocabulary/sourcelibrary-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sourcelibrary-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sourcelibrary-org/data-model/sourcelibrary-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sourcelibrary-org-data-model.yml
- group: build
  href: https://artifacts.apis.io/sourcelibrary-org/cli/sourcelibrary-org-cli.yml
  title: ''
  type: CLI
  url: cli/sourcelibrary-org-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://sourcelibrary.org/terms
- group: design
  href: https://artifacts.apis.io/sourcelibrary-org/conformance/sourcelibrary-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sourcelibrary-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sourcelibrary-org/llms/sourcelibrary-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcelibrary-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/sourcelibrary-org/mcp/sourcelibrary-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sourcelibrary-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sourcelibrary-org/well-known/sourcelibrary-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sourcelibrary-org-security.txt
- group: agent
  href: https://artifacts.apis.io/sourcelibrary-org/well-known/sourcelibrary-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sourcelibrary-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/sourcelibrary-org/hosts/sourcelibrary-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sourcelibrary-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/sourcelibrary-org/vendors/sourcelibrary-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sourcelibrary-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcelibrary.org/terms
- group: operate
  title: ''
  type: Support
  url: https://sourcelibrary.org/support
- group: build
  title: ''
  type: SDKs
  url: https://sourcelibrary.org/libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcelibrary.org/privacy
- group: start
  title: ''
  type: Login
  url: https://sourcelibrary.org/auth/signin
- group: docs
  title: ''
  type: APIReference
  url: https://sourcelibrary.org/developers
- group: auth
  href: https://artifacts.apis.io/sourcelibrary-org/security/sourcelibrary-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sourcelibrary-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sourcelibrary-org/security/sourcelibrary-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcelibrary-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcelibrary.org/
created: '2026-11-25'
description: Source Library is a non‑profit digital library that collects, translates, and makes ancient texts and manuscripts accessible to the public. By leveraging AI translation, it provides English versions of works that were previously unavailable, covering a wide range of subjects from philosophy and science to mysticism. The platform hosts tens of thousands of books, offering searchable access and detailed citations, aiming to preserve cultural heritage and support scholarly research worldwide.
image: https://sourcelibrary.org/og-image.jpg
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: sourcelibrary-org-post-api-mcp-request
jsonld:
- class_count: 1
  name: Sourcelibrary Org Context
  property_count: 4
  slug: sourcelibrary-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at sourcelibrary.org.
  name: Source Library MCP Server
  slug: sourcelibrary-org-mcp-yml
modified: '2026-11-25'
name: Source Library
nav: Providers
network: true
overview: 'Source Library is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Library, Ancient Texts, Translation, and Open Data.


  The Source Library catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Source Library''s developer surface includes CLI, support, API reference, and 19 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Source Library API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: sourcelibrary-org-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 27.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Source Library Domain Security
  slug: sourcelibrary-org-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Source Library Vulnerability Disclosure
  slug: sourcelibrary-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sourcelibrary-org
tags:
- Company
- Library
- Ancient Texts
- Translation
- Open Data
website: https://sourcelibrary.org/
---
