---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Simon Data Agentic Access
  operation_count: 2
  slug: simon-data-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 17
apis:
- baseURL: https://api.simondata.com/audience/v2
  baseurl_source: declared
  description: Contact profile lookup.
  name: Simon Data Contacts API
  phrasing_intents:
  - id: get-a-contact
    intent: Get a contact's profile for personalisation
    question: How do I personalise a customer's experience with their profile?
  phrasing_ops: 1
  slug: simon-data-contacts-api
- baseURL: https://simonsignal.com/http/v1
  baseurl_source: contract
  description: Event collection into the Simon Signal pipeline.
  name: Simon Data Events API
  phrasing_intents:
  - id: collectEvent
    intent: Send a single event to Simon Signal
    question: How do I send a single event into Simon Signal?
  phrasing_ops: 1
  slug: simon-data-events-api
artifact_total: 24
asyncapis:
- description: ''
  name: Simon Data Webhooks
  slug: simon-data-webhooks
collections:
- collection_type: open
  name: Simon Data Audience API
  slug: open-simon-data-audience-api
- collection_type: open
  name: Simon Data Event Ingestion API (Simon Signal)
  slug: open-simon-data-event-ingestion
common:
- group: other
  href: https://artifacts.apis.io/simon-data/capabilities/simon-data-capability-edges.yml
  title: Simon Data Business Capability Map
  type: CapabilityMap
  url: capabilities/simon-data-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/simon-data/overlays/simon-data-audience-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simon-data-audience-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/simon-data/overlays/simon-data-event-ingestion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simon-data-event-ingestion-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/simon-data/openapi/_original/simon-data-audience-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/simon-data-audience-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/simon-data/openapi/_original/simon-data-event-ingestion-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/simon-data-event-ingestion-openapi.yml
- group: agent
  href: https://artifacts.apis.io/simon-data/mcp/simon-data-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simon-data-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simon-data/well-known/simon-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simon-data-well-known.yml
- group: agent
  href: https://artifacts.apis.io/simon-data/llms/simon-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simon-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/simon-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/simon-data/agentic-access/simon-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simon-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simon-data/authentication/simon-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simon-data-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simon-data/scopes/simon-data-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simon-data-scopes.yml
- group: design
  href: https://artifacts.apis.io/simon-data/conventions/simon-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simon-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/simon-data/errors/simon-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simon-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simon-data/data-model/simon-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simon-data-data-model.yml
- group: design
  href: https://artifacts.apis.io/simon-data/lifecycle/simon-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simon-data-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simondata.com/
- group: operate
  href: https://artifacts.apis.io/simon-data/changelog/simon-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simon-data-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.simondata.com/changelog
- group: design
  href: https://artifacts.apis.io/simon-data/asyncapi/simon-data-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simon-data-webhooks.yml
- group: start
  href: https://artifacts.apis.io/simon-data/sandbox/simon-data-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/simon-data-sandbox.yml
- group: design
  href: https://artifacts.apis.io/simon-data/components/simon-data-components.yml
  title: ''
  type: Components
  url: components/simon-data-components.yml
- group: build
  href: https://artifacts.apis.io/simon-data/packages/simon-data-packages.yml
  title: ''
  type: Packages
  url: packages/simon-data-packages.yml
- group: design
  href: https://artifacts.apis.io/simon-data/conformance/simon-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simon-data-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.simon.ai/terms/security
- group: auth
  href: https://artifacts.apis.io/simon-data/security/simon-data-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simon-data-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.simon.ai/terms/security
- group: auth
  href: https://artifacts.apis.io/simon-data/security/simon-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simon-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simon-data/security/simon-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simon-data-domain-security.yml
- group: build
  href: https://artifacts.apis.io/simon-data/examples/
  title: ''
  type: Examples
  url: examples/
- group: docs
  href: https://artifacts.apis.io/simon-data/json-schema/simon-data-contact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/simon-data-contact-schema.json
- group: docs
  href: https://artifacts.apis.io/simon-data/json-schema/simon-data-event-payload-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/simon-data-event-payload-schema.json
- group: design
  href: https://artifacts.apis.io/simon-data/vocabulary/simon-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simon-data-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simon-data/json-ld/simon-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simon-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/simon-data/rules/simon-data-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/simon-data-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/simon-data/plans/simon-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simon-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simon-data/rate-limits/simon-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simon-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simon-data/finops/simon-data-finops.yml
  title: ''
  type: FinOps
  url: finops/simon-data-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.simon.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.simondata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simondata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.simondata.com/reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.simondata.com/reference/ingestion-and-egress-in-5-minutes
- group: operate
  title: ''
  type: Support
  url: https://docs.simondata.com/docs/support-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Radico
- group: company
  title: ''
  type: Blog
  url: https://www.simon.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simon.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.simondata.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simon.ai/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simon.ai/terms/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simon-ai-the-agentic-marketing-platform/
- group: other
  title: ''
  type: X
  url: https://x.com/simon_data
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@simon-ai-marketing-platform
- group: commercial
  href: https://artifacts.apis.io/simon-data/terms/simon-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simon-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simon-data/privacy/simon-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simon-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simon-data/compliance/simon-data-compliance.yml
  title: ''
  type: Attestations
  url: compliance/simon-data-compliance.yml
created: '2026-06-13'
description: 'Simon Data — now trading as Simon AI, and acquired by Monetate on 30 July 2026 — is a composable, AI-first customer data platform for marketing teams. It reads customer data directly from a cloud warehouse (Snowflake, BigQuery, Redshift, Azure) without ETL, resolves identity into unified profiles, and activates segments across email, SMS, push, paid media and 70-plus downstream tools including Braze, Iterable, Attentive, Klaviyo, Salesforce Marketing Cloud, Amazon Ads and The Trade Desk. Two callable APIs are published: the Simon Signal Event Ingestion API, which accepts fourteen documented behavioural and transactional event types at a single collect endpoint, and the premium Audience API, which returns one contact profile at a time for send-time personalisation. Outbound webhooks and a Real-Time Content client cover the reverse direction, calling customer endpoints at send time.'
examples:
- key_count: 2
  name: Simon Data Get Contact Example
  slug: simon-data-get-contact-example
- key_count: 8
  name: Simon Data Identify Example
  slug: simon-data-identify-example
- key_count: 9
  name: Simon Data Track Transaction Example
  slug: simon-data-track-transaction-example
finops:
- has_sources: true
  method: derived
  name: Simon Data Finops
  primary_unit: ''
  service_category: ''
  slug: simon-data-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simon-data.png
json_schemas:
- name: Simon Data Contact
  property_count: 2
  slug: simon-data-contact
- name: Simon Data Event Payload
  property_count: 12
  slug: simon-data-event-payload
jsonld:
- class_count: 4
  name: Simon Data Context
  property_count: 40
  slug: simon-data-context
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP requiring OAuth.
  name: Simon Data MCP Server
  slug: simon-data
modified: '2026-09-16'
name: Simon Data
nav: Providers
network: true
overview: 'Simon Data publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Contacts API and Events API. Tagged areas include Customer Data Platform, CDP, Marketing Automation, Audience Segmentation, and Event Tracking.


  The Simon Data catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Simon Data''s developer surface includes authentication, changelog, sandbox, code examples, documentation, API reference, getting-started guide, and 49 more developer resources.'
plans:
- name: Simon Data Plans Pricing
  plan_count: 1
  slug: simon-data-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Simon Data Rate Limits
  slug: simon-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Simon Data — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: simon-data-jsonschema-spectral-rules
scopes:
- name: Simon Data Scopes
  scope_count: 0
  slug: simon-data-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.16
  coverage:
    artifact_dirs: 43
    catalog_earned: 71.8
    catalog_earned_first_party: 16.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 28.0
    contract_quality: 69.9
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simon-data/simon-data-2026-06-20T193927.png
security:
- kind: authentication
  name: Simon Data Authentication
  slug: simon-data-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Simon Data Domain Security
  slug: simon-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Simon Data Vulnerability Disclosure
  slug: simon-data-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Simon Data Trust Center
  slug: simon-data-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Collect a Simon Signal event
  slug: simon-data-collect-signal-event
  url: https://artifacts.apis.io/simon-data/skills/simon-data-collect-signal-event.md
- name: Look up a Simon Data contact for personalisation
  slug: simon-data-lookup-contact-for-personalization
  url: https://artifacts.apis.io/simon-data/skills/simon-data-lookup-contact-for-personalization.md
slug: simon-data
tags:
- Customer Data Platform
- CDP
- Marketing Automation
- Audience Segmentation
- Event Tracking
- Data Ingestion
- Personalization
- Marketing Technology
- Identity Resolution
- Customer Profiles
- Journey Orchestration
- Snowflake
website: https://www.simon.ai/
---
