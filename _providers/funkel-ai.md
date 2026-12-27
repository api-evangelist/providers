---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 39.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Funkel AI platform providing lead generation and enrichment services.
  name: Funkel AI API
  slug: funkel-ai-api-2
- baseURL: https://api.funkel.ai
  baseurl_source: declared
  description: 'Funkel AI API as documented publicly: 90 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Funkel AI API
  slug: funkel-ai-api
artifact_total: 15
asyncapis:
- description: ''
  name: Funkel Ai Webhooks
  slug: funkel-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/funkel-ai/plans/funkel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/funkel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/funkel-ai/rules/funkel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/funkel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/funkel-ai/json-ld/funkel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/funkel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/funkel-ai/vocabulary/funkel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/funkel-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/funkel-ai/asyncapi/funkel-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/funkel-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/funkel-ai/data-model/funkel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/funkel-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/funkel-ai/changelog/funkel-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/funkel-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/funkel-ai/authentication/funkel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/funkel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/funkel-ai/conformance/funkel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/funkel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/funkel-ai/llms/funkel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funkel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/funkel-ai/mcp/funkel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/funkel-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/funkel-ai/well-known/funkel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/funkel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/funkel-ai/hosts/funkel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/funkel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/funkel-ai/vendors/funkel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/funkel-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://funkel.ai/doc/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://funkel.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://funkel.ai/help
- group: auth
  title: ''
  type: Security
  url: https://funkel.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://funkel.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://funkel.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://funkel.ai/blog
- group: start
  href: https://app.funkel.ai/signup?cadence=monthly
  title: ''
  type: SignUp
  url: https://app.funkel.ai/signup?utm_source=funkel.ai&utm_medium=marketing-site&utm_campaign=launch&utm_content=pricing&cadence=monthly
- group: auth
  href: https://artifacts.apis.io/funkel-ai/security/funkel-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/funkel-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/funkel-ai/security/funkel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funkel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://funkel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://funkel.ai/doc
- group: commercial
  title: ''
  type: Pricing
  url: https://funkel.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://funkel.ai/why-funkel
created: '2026-11-08'
description: Funkel AI helps B2B teams find qualified leads from public signals and company data, then keeps the source and fit reason beside each lead. It offers AI‑driven prospecting, LinkedIn and X outreach, and CSV enrichment, enabling sales teams to target buyers with a reason to engage.
image: https://funkel.ai/opengraph-image?5da9977355823554
json_schemas:
- name: GetApiAppsAppIdListsImportDraftsImportIdCommitResponse
  property_count: 2
  slug: funkel-ai-get-api-apps-app-id-lists-import-drafts-import-id-commit-response
- name: GetApiCompanyDecisionMakerImportsDraftIdBatchPreviewResponse
  property_count: 2
  slug: funkel-ai-get-api-company-decision-maker-imports-draft-id-batch-preview-response
- name: GetApiCompanyDecisionMakerImportsPreviewResponse
  property_count: 2
  slug: funkel-ai-get-api-company-decision-maker-imports-preview-response
- name: PostApiCompanyDecisionMakerImportsJobidApprovalRequest
  property_count: 2
  slug: funkel-ai-post-api-company-decision-maker-imports-jobid-approval-request
- name: PostApiWebhooksOutboundTestUrlResponse
  property_count: 2
  slug: funkel-ai-post-api-webhooks-outbound-test-url-response
jsonld:
- class_count: 5
  name: Funkel Ai Context
  property_count: 8
  slug: funkel-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.funkel.ai.
  name: Funkel AI MCP Server
  slug: funkel-ai-mcp-yml
modified: '2026-11-08'
name: Funkel AI
nav: Providers
network: true
overview: 'Funkel AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Sales Automation, Lead Generation, Artificial Intelligence, and Marketing.


  The Funkel AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Funkel AI''s developer surface includes changelog, authentication, support, engineering blog, signup flow, documentation, pricing, and 21 more developer resources.'
plans:
- name: Funkel AI Plans Pricing
  plan_count: 2
  slug: funkel-ai-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Funkel AI API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: funkel-ai-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 42.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/funkel-ai/funkel-ai-2026-12-08T211120.png
security:
- kind: authentication
  name: Funkel AI Authentication
  slug: funkel-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Funkel AI Domain Security
  slug: funkel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Funkel AI Vulnerability Disclosure
  slug: funkel-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: funkel-ai
tags:
- B2B
- Sales Automation
- Lead Generation
- Artificial Intelligence
- Marketing
website: https://funkel.ai/
---
