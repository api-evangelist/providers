---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for automating surveys and data collection, as described in the Guides documentation.
  name: Tellseed API
  slug: tellseed-api
- description: Tellseed API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tellseed API
  slug: tellseed-com-api
artifact_total: 9
asyncapis:
- description: ''
  name: Tellseed Com Webhooks
  slug: tellseed-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/tellseed-com/plans/tellseed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tellseed-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tellseed-com/rules/tellseed-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tellseed-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tellseed-com/json-ld/tellseed-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tellseed-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tellseed-com/vocabulary/tellseed-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tellseed-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tellseed-com/asyncapi/tellseed-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tellseed-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tellseed-com/data-model/tellseed-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tellseed-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tellseed-com/authentication/tellseed-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tellseed-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tellseed-com/conformance/tellseed-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tellseed-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tellseed-com/llms/tellseed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tellseed-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tellseed-com/hosts/tellseed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tellseed-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tellseed-com/vendors/tellseed-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tellseed-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tellseed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tellseed.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tellseed.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://tellseed.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://tellseed.com/mcp
- group: auth
  href: https://artifacts.apis.io/tellseed-com/security/tellseed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tellseed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tellseed.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite documentation pages.
  evidence:
  - status: 200
    url: https://tellseed.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tellseed provides a platform for creating surveys and data collection campaigns powered by AI agents. Users can describe a goal, and the system drafts questions, campaign settings, and a shareable page for respondents. Results can be reviewed, approved, and exported for further analysis or AI training. The service supports customer feedback, community polling, research studies, and classification tasks, offering both a web UI and API integration for automation.
image: https://tellseed.com/social/tellseed.png
json_schemas:
- name: GetApiAutomationAnswersSubmissionidResponse
  property_count: 3
  slug: tellseed-com-get-api-automation-answers-submissionid-response
jsonld:
- class_count: 1
  name: Tellseed Com Context
  property_count: 3
  slug: tellseed-com-context
layout: provider
modified: '2026-11-26'
name: Tellseed
nav: Providers
network: true
overview: 'Tellseed is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Surveys, Data Collection, Automation, and Customer Feedback.


  The Tellseed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tellseed''s developer surface includes authentication, pricing, documentation, getting-started guide, and 14 more developer resources.'
plans:
- name: Tellseed Plans Pricing
  plan_count: 3
  slug: tellseed-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Tellseed API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tellseed-com-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 33.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.9
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tellseed Authentication
  slug: tellseed-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tellseed Domain Security
  slug: tellseed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tellseed-com
tags:
- Artificial Intelligence
- Surveys
- Data Collection
- Automation
- Customer Feedback
website: https://tellseed.com/
---
