---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Evermuse Agentic Access
  operation_count: 3
  slug: evermuse-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.evermuse.com
  baseurl_source: declared
  description: Send data to Evermuse
  name: Evermuse Ingestion API
  phrasing_intents:
  - id: ingestRecords
    intent: Submit records for ingestion
    question: How do I send my records into Evermuse for analysis?
  - id: listBatches
    intent: List submitted ingestion batches
    question: Which ingestion batches have I submitted?
  - id: getBatchStatus
    intent: Check an ingestion batch's status
    question: Has my ingestion batch finished processing?
  phrasing_ops: 3
  slug: evermuse-ingestion-api
artifact_total: 15
collections:
- collection_type: open
  name: Evermuse ingestion API
  slug: open-evermuse-ingestion-api
common:
- group: commercial
  href: https://artifacts.apis.io/evermuse/plans/evermuse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evermuse-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/evermuse/overlays/evermuse-ingest-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evermuse-ingest-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://evermuse.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evermuse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evermuse.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evermuse.com/api-reference/index
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evermuse.com/
- group: company
  title: ''
  type: Blog
  url: https://www.evermuse.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.evermuse.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evermuse.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.evermuse.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evermuse.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evermuse.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://evermuse.checkly-status-page.com/
- group: operate
  href: https://artifacts.apis.io/evermuse/changelog/evermuse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/evermuse-changelog.yml
- group: design
  href: https://artifacts.apis.io/evermuse/lifecycle/evermuse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evermuse-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/evermuse/authentication/evermuse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evermuse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evermuse/scopes/evermuse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/evermuse-scopes.yml
- group: design
  href: https://artifacts.apis.io/evermuse/conventions/evermuse-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/evermuse-conventions.yml
- group: design
  href: https://artifacts.apis.io/evermuse/conventions/evermuse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evermuse-conventions.yml
- group: agent
  href: https://artifacts.apis.io/evermuse/mcp/evermuse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evermuse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evermuse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/evermuse/well-known/evermuse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evermuse-well-known.yml
- group: design
  href: https://artifacts.apis.io/evermuse/conformance/evermuse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evermuse-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.evermuse.com/security
- group: auth
  href: https://artifacts.apis.io/evermuse/security/evermuse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/evermuse-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.evermuse.com/security
- group: auth
  href: https://artifacts.apis.io/evermuse/security/evermuse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evermuse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evermuse/security/evermuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evermuse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evermuse/agentic-access/evermuse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evermuse-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/evermuse/terms/evermuse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evermuse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evermuse/privacy/evermuse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evermuse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evermuse/compliance/evermuse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evermuse-compliance.yml
- group: other
  href: https://artifacts.apis.io/evermuse/eligibility/evermuse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evermuse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evermuse/ai-preferences/evermuse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evermuse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evermuse/data-license/evermuse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evermuse-data-license.yml
created: '2026-07-17'
description: Evermuse is an AI advisor for product teams that turns every customer signal — sales and success calls, support conversations, meeting notes, emails, surveys, and reviews — into code-ready, well-researched feature specifications. Its Ingestion API accepts records wrapped in a canonical Integration Envelope (JSON or NDJSON), validates, normalizes, deduplicates, and stores them in the Evermuse Data Lake for AI analysis into user needs, feature requests, and prioritized opportunities. Evermuse also publishes a hosted, OAuth 2.1-protected Model Context Protocol (MCP) server that plugs Claude, ChatGPT, Cursor, and other agents directly into a workspace's real customer evidence and live roadmap.
finops:
- has_sources: true
  method: derived
  name: Evermuse Finops
  primary_unit: month, billed annually
  service_category: ''
  slug: evermuse-finops
  template: false
image: https://www.evermuse.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.evermuse.com.
  name: Evermuse MCP Server
  slug: evermuse-mcp-yml
modified: '2026-07-19'
name: Evermuse
nav: Providers
network: true
overview: 'Evermuse publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Ingestion API. Tagged areas include Company, Product Management, Customer Feedback, Voice of Customer, and Artificial Intelligence.


  The Evermuse catalog on APIs.io includes 1 Spectral governance ruleset.


  Evermuse''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Evermuse Plans Pricing
  plan_count: 4
  slug: evermuse-plans-pricing
- name: Evermuse Price Estimates
  plan_count: 0
  slug: evermuse-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Evermuse API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 3
  slug: evermuse-rules
scopes:
- name: Evermuse Scopes
  scope_count: 3
  slug: evermuse-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.42
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 66.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evermuse/evermuse-2026-07-25T213734.png
security:
- kind: authentication
  name: Evermuse Authentication
  slug: evermuse-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Evermuse Domain Security
  slug: evermuse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Evermuse Vulnerability Disclosure
  slug: evermuse-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Evermuse Trust Center
  slug: evermuse-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Ingest records and track the batch
  slug: evermuse-ingest-and-track
  url: https://artifacts.apis.io/evermuse/skills/evermuse-ingest-and-track.md
- name: Audit recent ingestion batches
  slug: evermuse-list-batches
  url: https://artifacts.apis.io/evermuse/skills/evermuse-list-batches.md
slug: evermuse
tags:
- Company
- Product Management
- Customer Feedback
- Voice of Customer
- Artificial Intelligence
- Data Ingestion
- Product Analytics
- MCP
- Developer Tools
website: https://evermuse.com
---
