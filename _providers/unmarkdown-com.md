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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Unmarkdown Agentic Access
  operation_count: 13
  slug: unmarkdown-com-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.unmarkdown.com/v1
  baseurl_source: declared
  description: The Convert API from Unmarkdown, for convert.
  name: Unmarkdown Convert API
  slug: unmarkdown-com-convert-api
- baseURL: https://api.unmarkdown.com/v1
  baseurl_source: declared
  description: The Demo API from Unmarkdown, for demo.
  name: Unmarkdown Demo API
  slug: unmarkdown-com-demo-api
- baseURL: https://api.unmarkdown.com/v1
  baseurl_source: declared
  description: The Documents API from Unmarkdown, for documents.
  name: Unmarkdown Documents API
  slug: unmarkdown-com-documents-api
- baseURL: https://api.unmarkdown.com/v1
  baseurl_source: declared
  description: The Templates API from Unmarkdown, for templates.
  name: Unmarkdown Templates API
  slug: unmarkdown-com-templates-api
- baseURL: https://api.unmarkdown.com/v1
  baseurl_source: declared
  description: The Usage API from Unmarkdown, for usage.
  name: Unmarkdown Usage API
  slug: unmarkdown-com-usage-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/unmarkdown-com/agentic-access/unmarkdown-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unmarkdown-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/unmarkdown-com/plans/unmarkdown-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unmarkdown-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unmarkdown-com/rules/unmarkdown-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unmarkdown-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unmarkdown-com/json-ld/unmarkdown-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unmarkdown-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unmarkdown-com/vocabulary/unmarkdown-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unmarkdown-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unmarkdown-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unmarkdown-com/data-model/unmarkdown-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unmarkdown-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/unmarkdown-com/errors/unmarkdown-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unmarkdown-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unmarkdown-com/conformance/unmarkdown-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unmarkdown-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unmarkdown-com/llms/unmarkdown-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unmarkdown-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/unmarkdown-com/well-known/unmarkdown-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unmarkdown-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unmarkdown-com/hosts/unmarkdown-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unmarkdown-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unmarkdown-com/vendors/unmarkdown-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unmarkdown-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unmarkdown.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UnMarkdown
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unmarkdown.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.unmarkdown.com/resources/changelog
- group: auth
  href: https://artifacts.apis.io/unmarkdown-com/authentication/unmarkdown-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unmarkdown-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unmarkdown-com/security/unmarkdown-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unmarkdown-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unmarkdown.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unmarkdown.com/
- group: docs
  title: ''
  type: APIReference
  url: https://unmarkdown.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://unmarkdown.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://unmarkdown.com/help
- group: company
  title: ''
  type: Blog
  url: https://unmarkdown.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unmarkdown.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unmarkdown.com/terms
created: '2026-11-27'
description: Unmarkdown provides a markdown conversion and publishing platform that lets users write or paste markdown, select from 62 professional templates, and publish instantly to a shareable URL. It formats the content for destinations such as Google Docs, Microsoft Word, Slack, Email and plain text. The service is aimed at developers and other users who need to create and distribute formatted documents quickly.
json_schemas:
- name: ConvertRequest
  property_count: 4
  slug: unmarkdown-com-convert-request
- name: CreateAndPublishRequest
  property_count: 6
  slug: unmarkdown-com-create-and-publish-request
- name: CreateDocumentRequest
  property_count: 4
  slug: unmarkdown-com-create-document-request
- name: DocumentResponse
  property_count: 14
  slug: unmarkdown-com-document-response
- name: PublishRequest
  property_count: 5
  slug: unmarkdown-com-publish-request
- name: PublishResponse
  property_count: 7
  slug: unmarkdown-com-publish-response
jsonld:
- class_count: 19
  name: Unmarkdown Com Context
  property_count: 35
  slug: unmarkdown-com-context
layout: provider
modified: '2026-11-27'
name: Unmarkdown
nav: Providers
network: true
overview: 'Unmarkdown publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Convert API, Demo API, Documents API, and 2 more. Tagged areas include Markdown, Publishing, Templates, Developers, and Document Formatting.


  The Unmarkdown catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unmarkdown''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 20 more developer resources.'
plans:
- name: Unmarkdown Plans Pricing
  plan_count: 2
  slug: unmarkdown-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Unmarkdown API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: unmarkdown-com-rules
score:
  band: developing
  composite: 51.9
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
    base: 51.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 57.6
    discoverability: 69.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unmarkdown Authentication
  slug: unmarkdown-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unmarkdown Domain Security
  slug: unmarkdown-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: unmarkdown-com-create-and-publish-document
  slug: unmarkdown-com-create-and-publish-document
  url: https://artifacts.apis.io/unmarkdown-com/skills/unmarkdown-com-create-and-publish-document.md
slug: unmarkdown-com
tags:
- Markdown
- Publishing
- Templates
- Developers
- Document Formatting
- Destination
website: https://unmarkdown.com/
---
