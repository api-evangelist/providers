---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: FlexFiles Agentic Access
  operation_count: 16
  slug: flexfiles-io-agentic-access
  summary_line: 16 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.flexfiles.io/api/v1
  baseurl_source: declared
  description: The Auth Check API from FlexFiles, for auth check.
  name: FlexFiles Auth Check API
  slug: flexfiles-io-auth-check-api
- baseURL: https://api.flexfiles.io/api/v1
  baseurl_source: declared
  description: The Contacts API from FlexFiles, for contacts.
  name: FlexFiles Contacts API
  slug: flexfiles-io-contacts-api
- baseURL: https://api.flexfiles.io/api/v1
  baseurl_source: declared
  description: The Conversions API from FlexFiles, for conversions.
  name: FlexFiles Conversions API
  slug: flexfiles-io-conversions-api
- baseURL: https://api.flexfiles.io/api/v1
  baseurl_source: declared
  description: The Document requests API from FlexFiles, for document requests.
  name: FlexFiles Document requests API
  slug: flexfiles-io-document-requests-api
- baseURL: https://api.flexfiles.io/api/v1
  baseurl_source: declared
  description: The Tools API from FlexFiles, for tools.
  name: FlexFiles Tools API
  slug: flexfiles-io-tools-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/flexfiles-io/agentic-access/flexfiles-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexfiles-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flexfiles-io/plans/flexfiles-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexfiles-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flexfiles-io/rules/flexfiles-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flexfiles-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flexfiles-io/json-ld/flexfiles-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flexfiles-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flexfiles-io/vocabulary/flexfiles-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flexfiles-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flexfiles-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flexfiles-io/data-model/flexfiles-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexfiles-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/flexfiles-io/errors/flexfiles-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexfiles-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flexfiles-io/conformance/flexfiles-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexfiles-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexfiles-io/llms/flexfiles-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexfiles-io-llms.txt
- group: other
  href: https://artifacts.apis.io/flexfiles-io/hosts/flexfiles-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flexfiles-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flexfiles-io/packages/flexfiles-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flexfiles-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flexfiles-io/packages/flexfiles-io-packages.yml
  title: ''
  type: Packages
  url: packages/flexfiles-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexfiles.io/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexfiles.io/en/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/gulzarali-packages/flexfiles-mcp/releases/latest
- group: start
  title: ''
  type: GettingStarted
  url: https://flexfiles.io/en/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://flexfiles.io/en/docs/developer-api/api-reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexfiles
- group: auth
  href: https://artifacts.apis.io/flexfiles-io/authentication/flexfiles-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexfiles-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flexfiles-io/security/flexfiles-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexfiles-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexfiles.io
- group: docs
  title: ''
  type: Documentation
  url: https://flexfiles.io/en/docs/developer-api
- group: company
  title: ''
  type: Blog
  url: https://flexfiles.io/resources/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://flexfiles.io/en/pricing
- group: operate
  title: ''
  type: Contact
  url: https://flexfiles.io/en/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://flexfiles.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: FlexFiles provides online tools to convert, compress, merge, split and edit PDFs and other files, along with e‑signatures, workflows, team workspaces and an AI document assistant. Users can automate file conversions via a REST API, integrate with Zapier, and manage documents in secure workspaces.
image: https://flexfiles.io/assets/og-image-1200x630.png
json_schemas:
- name: Contact
  property_count: 11
  slug: flexfiles-io-contact
- name: ConversionResult
  property_count: 9
  slug: flexfiles-io-conversion-result
- name: Conversion
  property_count: 10
  slug: flexfiles-io-conversion
- name: DocumentRequestEvent
  property_count: 6
  slug: flexfiles-io-document-request-event
- name: DocumentRequest
  property_count: 13
  slug: flexfiles-io-document-request
- name: Tool
  property_count: 10
  slug: flexfiles-io-tool
jsonld:
- class_count: 12
  name: Flexfiles Io Context
  property_count: 65
  slug: flexfiles-io-context
layout: provider
modified: '2026-12-21'
name: FlexFiles
nav: Providers
network: true
overview: 'FlexFiles publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth Check API, Contacts API, Conversions API, and 2 more. Tagged areas include Document Conversion, AI Document Assistant, and E-Signature.


  The FlexFiles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlexFiles'' developer surface includes changelog, getting-started guide, API reference, authentication, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: FlexFiles Plans Pricing
  plan_count: 4
  slug: flexfiles-io-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: FlexFiles API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 4
  slug: flexfiles-io-rules
score:
  band: developing
  composite: 49.5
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
    base: 49.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FlexFiles Authentication
  slug: flexfiles-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FlexFiles Domain Security
  slug: flexfiles-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: flexfiles-io-convert-file
  slug: flexfiles-io-convert-file
  url: https://artifacts.apis.io/flexfiles-io/skills/flexfiles-io-convert-file.md
- name: flexfiles-io-manage-document-request
  slug: flexfiles-io-manage-document-request
  url: https://artifacts.apis.io/flexfiles-io/skills/flexfiles-io-manage-document-request.md
slug: flexfiles-io
tags:
- Document Conversion
- AI Document Assistant
- E-Signature
website: https://flexfiles.io
---
