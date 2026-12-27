---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 37.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Webtzm provides a public forms API documented at the developer portal.
  name: Webtzm API
  slug: webtzm-api
- description: Webtzm API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Webtzm API
  slug: webtzm-com-api
artifact_total: 10
asyncapis:
- description: ''
  name: Webtzm Com Webhooks
  slug: webtzm-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/webtzm-com/plans/webtzm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webtzm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webtzm-com/rules/webtzm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/webtzm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/webtzm-com/json-ld/webtzm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webtzm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/webtzm-com/vocabulary/webtzm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webtzm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webtzm-com/asyncapi/webtzm-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webtzm-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webtzm-com/data-model/webtzm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webtzm-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/webtzm-com/changelog/webtzm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webtzm-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/webtzm-com/conformance/webtzm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webtzm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webtzm-com/llms/webtzm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webtzm-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/webtzm-com/well-known/webtzm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webtzm-com-security.txt
- group: agent
  href: https://artifacts.apis.io/webtzm-com/well-known/webtzm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webtzm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webtzm-com/hosts/webtzm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webtzm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webtzm-com/vendors/webtzm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webtzm-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://webtzm.com/status
- group: auth
  title: ''
  type: Security
  url: https://webtzm.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://webtzm.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://webtzm.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/webtzm-com/security/webtzm-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/webtzm-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/webtzm-com/security/webtzm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webtzm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webtzm-com/security/webtzm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webtzm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webtzm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://webtzm.com/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webtzm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webtzm.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://webtzm.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://webtzm.com/pricing
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: timeout
    url: https://api.webtzm.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Webtzm provides public forms that integrate directly with Google Workspace, allowing users to collect submissions from websites and automatically route them to Google Sheets, Docs, or JSON files without needing a custom backend. The service offers various plans, including a free tier, and emphasizes security and privacy, with clear terms and privacy policies. It targets businesses and individuals seeking simple form solutions that sync with Google services.
image: https://webtzm.com/assets/og/webtzm-share.png
json_schemas:
- name: PostSubmitRequest
  property_count: 3
  slug: webtzm-com-post-submit-request
jsonld:
- class_count: 1
  name: Webtzm Com Context
  property_count: 3
  slug: webtzm-com-context
layout: provider
modified: '2026-11-28'
name: Webtzm
nav: Providers
network: true
overview: 'Webtzm is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Forms, Google Workspace, No-Code, File Uploads, and AI Assistant.


  The Webtzm catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Webtzm''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Webtzm Plans Pricing
  plan_count: 3
  slug: webtzm-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Webtzm API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: webtzm-com-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 17.9
      score: 36.7
      weight: 0.15
    base: 38.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Webtzm Domain Security
  slug: webtzm-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Webtzm Vulnerability Disclosure
  slug: webtzm-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Webtzm Trust Center
  slug: webtzm-com-trust-center
  summary_line: trust center published
slug: webtzm-com
tags:
- Forms
- Google Workspace
- No-Code
- File Uploads
- AI Assistant
- Pricing
website: https://webtzm.com/
---
