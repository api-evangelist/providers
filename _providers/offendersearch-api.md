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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Offendersearch API Agentic Access
  operation_count: 36
  slug: offendersearch-api-agentic-access
  summary_line: 36 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Account API from Offendersearch API — 1 operation(s) for account.
  name: Offendersearch API Account API
  slug: offendersearch-api-account-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Admin API from Offendersearch API — 11 operation(s) for admin.
  name: Offendersearch API Admin API
  slug: offendersearch-api-admin-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Auth API from Offendersearch API — 2 operation(s) for auth.
  name: Offendersearch API Auth API
  slug: offendersearch-api-auth-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Batch API from Offendersearch API — 1 operation(s) for batch.
  name: Offendersearch API Batch API
  slug: offendersearch-api-batch-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Billing API from Offendersearch API — 1 operation(s) for billing.
  name: Offendersearch API Billing API
  slug: offendersearch-api-billing-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Compat API from Offendersearch API — 1 operation(s) for compat.
  name: Offendersearch API Compat API
  slug: offendersearch-api-compat-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Keys API from Offendersearch API — 3 operation(s) for keys.
  name: Offendersearch API Keys API
  slug: offendersearch-api-keys-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Proof Docs API from Offendersearch API — 1 operation(s) for proof docs.
  name: Offendersearch API Proof Docs API
  slug: offendersearch-api-proof-docs-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Records API from Offendersearch API — 1 operation(s) for records.
  name: Offendersearch API Records API
  slug: offendersearch-api-records-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Report API from Offendersearch API — 1 operation(s) for report.
  name: Offendersearch API Report API
  slug: offendersearch-api-report-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Search API from Offendersearch API — 1 operation(s) for search.
  name: Offendersearch API Search API
  slug: offendersearch-api-search-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Searches API from Offendersearch API — 3 operation(s) for searches.
  name: Offendersearch API Searches API
  slug: offendersearch-api-searches-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Sources API from Offendersearch API — 1 operation(s) for sources.
  name: Offendersearch API Sources API
  slug: offendersearch-api-sources-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Support API from Offendersearch API — 1 operation(s) for support.
  name: Offendersearch API Support API
  slug: offendersearch-api-support-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Team API from Offendersearch API — 2 operation(s) for team.
  name: Offendersearch API Team API
  slug: offendersearch-api-team-api
- baseURL: https://api.offendersearch.app
  baseurl_source: declared
  description: The Usage API from Offendersearch API — 1 operation(s) for usage.
  name: Offendersearch API Usage API
  slug: offendersearch-api-usage-api
artifact_total: 29
asyncapis:
- description: ''
  name: Offendersearch Api Webhooks
  slug: offendersearch-api-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.offendersearch.app/blog
- group: company
  title: ''
  type: Website
  url: https://www.offendersearch.app/
- group: other
  href: https://artifacts.apis.io/offendersearch-api/overlays/offendersearch-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/offendersearch-api-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/offendersearch-api/agentic-access/offendersearch-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/offendersearch-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/offendersearch-api/security/offendersearch-api-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/offendersearch-api-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/offendersearch-api/security/offendersearch-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offendersearch-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/offendersearch-api/authentication/offendersearch-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/offendersearch-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/offendersearch-api/well-known/offendersearch-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offendersearch-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/offendersearch-api/well-known/offendersearch-api-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/offendersearch-api-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/offendersearch-api/llms/offendersearch-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offendersearch-api-llms.txt
- group: design
  href: https://artifacts.apis.io/offendersearch-api/conventions/offendersearch-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/offendersearch-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/offendersearch-api/conventions/offendersearch-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/offendersearch-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/offendersearch-api/errors/offendersearch-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/offendersearch-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/offendersearch-api/lifecycle/offendersearch-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/offendersearch-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/offendersearch-api/conformance/offendersearch-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/offendersearch-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/offendersearch-api/data-model/offendersearch-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/offendersearch-api-data-model.yml
- group: build
  href: https://artifacts.apis.io/offendersearch-api/packages/offendersearch-api-packages.yml
  title: ''
  type: Packages
  url: packages/offendersearch-api-packages.yml
- group: commercial
  href: https://artifacts.apis.io/offendersearch-api/plans/offendersearch-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offendersearch-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/offendersearch-api/rate-limits/offendersearch-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/offendersearch-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/offendersearch-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://offendersearch.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://offendersearch.app/sign-up
- group: start
  title: ''
  type: Login
  url: https://offendersearch.app/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offendersearch.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offendersearch.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://offendersearch.app/contact
- group: commercial
  href: https://artifacts.apis.io/offendersearch-api/terms/offendersearch-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/offendersearch-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/offendersearch-api/privacy/offendersearch-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/offendersearch-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/offendersearch-api/eligibility/offendersearch-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/offendersearch-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/offendersearch-api/ai-preferences/offendersearch-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/offendersearch-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/offendersearch-api/data-license/offendersearch-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/offendersearch-api-data-license.yml
created: '2026-08-18'
description: 'Offendersearch, Inc. operates a REST API that unifies US sex-offender registry data — all 50 states, the District of Columbia, the US territories and NSOPW, 58 registries in all — behind a single authenticated endpoint. One call searches every jurisdiction and returns scored, de-duplicated records in one normalized 76-field schema, each carrying per-source provenance, a deep link back to the originating registry, and its own lastCheckedAt timestamp. Its defining contract is completeness labelling: an incomplete search is reported as partial with per-source status and a closed incompleteReason enum rather than returned as a silently empty result, so a zero from a registry that did not finish reads as UNKNOWN rather than NO MATCH. The API offers synchronous, asynchronous (with signed webhooks and Idempotency-Key retries) and 1,000-row batch/CSV modes, per-request freshness tiers, consolidated timestamped verification-report PDFs with a citation on every record, and a drop-in
  offenders.io compatibility endpoint. It publishes an OpenAPI 3.1 contract in JSON and YAML, an RFC 9727 api-catalog, an llms.txt, a markdown twin of every documentation page, and a documented (private-beta) MCP server. Pricing is purely metered at $0.15 per call, $0.11 above 2,000 a month. Offendersearch is expressly not a consumer reporting agency and its results are not a consumer report.'
finops:
- has_sources: true
  method: derived
  name: Offendersearch API Finops
  primary_unit: search
  service_category: ''
  slug: offendersearch-api-finops
  template: false
image: https://offendersearch.app/opengraph-image.png
layout: provider
modified: '2026-10-06'
name: Offendersearch API
nav: Providers
network: true
overview: 'Offendersearch API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Admin API, Auth API, and 13 more. Tagged areas include Background Checks, Identity Verification, Public Records, Criminal Records, and Compliance.


  The Offendersearch API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Offendersearch API''s developer surface includes engineering blog, authentication, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Offendersearch API Plans Pricing
  plan_count: 12
  slug: offendersearch-api-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Offendersearch API Rate Limits
  slug: offendersearch-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Offendersearch API API Rules
  rule_count: 57
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 15
  slug: offendersearch-api-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 12.1
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.73
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 63.0
    developer_ergonomics: 57.6
    discoverability: 81.7
    operational_transparency: 7.1
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/offendersearch-api/offendersearch-api-2026-09-02T150826.png
security:
- kind: authentication
  name: Offendersearch API Authentication
  slug: offendersearch-api-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Offendersearch API Domain Security
  slug: offendersearch-api-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Offendersearch API Trust Center
  slug: offendersearch-api-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: offendersearch-bulk-screening
  slug: offendersearch-api-bulk-screening
- name: offendersearch-coverage-check
  slug: offendersearch-api-coverage-check
- name: offendersearch-nationwide-search
  slug: offendersearch-api-nationwide-search
- name: offendersearch-verification-report
  slug: offendersearch-api-verification-report
slug: offendersearch-api
tags:
- Background Checks
- Identity Verification
- Public Records
- Criminal Records
- Compliance
- Trust and Safety
- Human Resources
- Recruiting
- PropTech
- Tenant Screening
- Healthcare Screening
- Data API
- MCP Server
- Agent-Native
website: https://www.offendersearch.app/
---
