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
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 0
  name: programmes-net Agentic Access
  operation_count: 174
  slug: programmes-net-agentic-access
  summary_line: 174 operations · 85 acting
api_count: 3
apis:
- baseURL: https://programmes.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Converters API from programmes-net — 29 operation(s) for converters.
  name: programmes-net Converters API
  slug: programmes-net-converters-api
- baseURL: https://programmes.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Cryptography & Hashing API from programmes-net — 12 operation(s) for cryptography & hashing.
  name: programmes-net Cryptography & Hashing API
  slug: programmes-net-cryptography-hashing-api
- baseURL: https://programmes.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Encoders & Decoders API from programmes-net — 13 operation(s) for encoders & decoders.
  name: programmes-net Encoders & Decoders API
  slug: programmes-net-encoders-decoders-api
- baseURL: https://programmes.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Formatters & Validators API from programmes-net — 8 operation(s) for formatters & validators.
  name: programmes-net Formatters & Validators API
  slug: programmes-net-formatters-validators-api
- baseURL: https://programmes.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Text Tools API from programmes-net — 11 operation(s) for text tools.
  name: programmes-net Text Tools API
  slug: programmes-net-text-tools-api
- baseURL: https://programmes.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Web Tools API from programmes-net — 14 operation(s) for web tools.
  name: programmes-net Web Tools API
  slug: programmes-net-web-tools-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/programmes-net/agentic-access/programmes-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/programmes-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/programmes-net/rules/programmes-net-rules.yml
  title: ''
  type: Spectral
  url: rules/programmes-net-rules.yml
- group: design
  href: https://artifacts.apis.io/programmes-net/json-ld/programmes-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/programmes-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/programmes-net/vocabulary/programmes-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/programmes-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/programmes-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/programmes-net/data-model/programmes-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/programmes-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/programmes-net/security/programmes-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/programmes-net-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/programmes-net/errors/programmes-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/programmes-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/programmes-net/conformance/programmes-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/programmes-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/programmes-net/llms/programmes-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/programmes-net-llms.txt
- group: build
  href: https://artifacts.apis.io/programmes-net/mcp/programmes-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/programmes-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/programmes-net/mcp/programmes-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/programmes-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/programmes-net/well-known/programmes-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/programmes-net-security.txt
- group: agent
  href: https://artifacts.apis.io/programmes-net/well-known/programmes-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/programmes-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/programmes-net/hosts/programmes-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/programmes-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/programmes-net/vendors/programmes-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/programmes-net-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://programmes.net/resources/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://programmes.net/resources/guides/getting-started-with-git
- group: auth
  href: https://artifacts.apis.io/programmes-net/security/programmes-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/programmes-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/programmes-net/security/programmes-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/programmes-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://programmes.net/
- group: docs
  title: ''
  type: APIReference
  url: https://programmes.net/api/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://programmes.net/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://programmes.net/privacy
- group: other
  href: https://artifacts.apis.io/programmes-net/privacy/programmes-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/programmes-net-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://programmes.net/.well-known/agent-skills/index.json
created: '2026-10-31'
description: programmes.net is a free developer tools and reference site offering 96 in‑browser tools, over 2,158 answer‑first reference pages, a terminal interface, a public REST API and an MCP server for AI agents. It provides utilities for JSON, JWT, base64, hashing, UUID, cron, regex, and many other tasks, all free and without requiring sign‑up or API keys. The site also offers markdown versions of reference pages, a sitemap, llms.txt for language models, and an OpenAPI 3.1 specification at /api/openapi.json.
image: https://programmes.net/logo.png
json_schemas:
- name: base-n.encode
  property_count: 3
  slug: programmes-net-base-n-encode
- name: compress.compress
  property_count: 3
  slug: programmes-net-compress-compress
- name: compress.decompress
  property_count: 3
  slug: programmes-net-compress-decompress
- name: date-calc.add
  property_count: 3
  slug: programmes-net-date-calc-add
- name: date-calc.elapsed
  property_count: 3
  slug: programmes-net-date-calc-elapsed
- name: env-json.to-env
  property_count: 3
  slug: programmes-net-env-json-to-env
- name: html-entity.encode
  property_count: 3
  slug: programmes-net-html-entity-encode
- name: html.format
  property_count: 3
  slug: programmes-net-html-format
- name: html-markdown.convert
  property_count: 3
  slug: programmes-net-html-markdown-convert
- name: id-decoder.decode
  property_count: 3
  slug: programmes-net-id-decoder-decode
- name: json-csv.json-to-csv
  property_count: 3
  slug: programmes-net-json-csv-json-to-csv
- name: json-schema-validator.validate
  property_count: 3
  slug: programmes-net-json-schema-validator-validate
- name: jsonc.format
  property_count: 3
  slug: programmes-net-jsonc-format
- name: lorem.generate
  property_count: 3
  slug: programmes-net-lorem-generate
- name: luhn.validate
  property_count: 3
  slug: programmes-net-luhn-validate
- name: password.generate
  property_count: 3
  slug: programmes-net-password-generate
- name: robots-txt.build
  property_count: 3
  slug: programmes-net-robots-txt-build
- name: saml-decoder.decode
  property_count: 3
  slug: programmes-net-saml-decoder-decode
- name: semver.bump
  property_count: 3
  slug: programmes-net-semver-bump
- name: semver.satisfies
  property_count: 3
  slug: programmes-net-semver-satisfies
- name: sql.beautify
  property_count: 3
  slug: programmes-net-sql-beautify
- name: text-cleanup.clean
  property_count: 3
  slug: programmes-net-text-cleanup-clean
- name: utm.batch
  property_count: 3
  slug: programmes-net-utm-batch
- name: utm.build
  property_count: 3
  slug: programmes-net-utm-build
jsonld:
- class_count: 120
  name: Programmes Net Context
  property_count: 11
  slug: programmes-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at programmes.net.
  name: programmes-net MCP Server
  slug: programmes-net-mcp-yml
modified: '2026-10-31'
name: programmes-net
nav: Providers
network: true
overview: 'programmes-net publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Converters API, Cryptography & Hashing API, Encoders & Decoders API, and 3 more. Tagged areas include Company, Developer Tools, OpenAPI, and MCP.


  The programmes-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  programmes-net''s developer surface includes documentation, getting-started guide, API reference, support, and 22 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: programmes-net API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: programmes-net-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 38.8
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/programmes-net/programmes-net-2026-11-03T141533.png
security:
- kind: authentication
  name: programmes-net Authentication
  slug: programmes-net-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: programmes-net Domain Security
  slug: programmes-net-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: programmes-net Vulnerability Disclosure
  slug: programmes-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: json
  slug: programmes-net-json
  url: https://artifacts.apis.io/programmes-net/skills/programmes-net-json.md
slug: programmes-net
tags:
- Company
- Developer Tools
- OpenAPI
- MCP
website: https://programmes.net/
---
