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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dext Agentic Access
  operation_count: 3
  slug: dext-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.precision.dext.com
  baseurl_source: declared
  description: Practice client data-health metrics and activity statistics
  name: Dext Clients API
  phrasing_intents:
  - id: listClients
    intent: List clients
    question: Which clients does my API token have access to?
  - id: getClient
    intent: Get a client's data-health metrics
    question: How healthy is a particular client's data?
  - id: getClientActivityStats
    intent: Get a client's activity statistics
    question: How much activity does a client have on average?
  phrasing_ops: 3
  slug: dext-clients-api
artifact_total: 18
collections:
- collection_type: open
  name: Dext Data Health & Insights Clients API
  slug: open-dext-clients-api
common:
- group: agent
  href: https://artifacts.apis.io/dext/agentic-access/dext-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dext-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dext/finops/dext-finops.yml
  title: ''
  type: FinOps
  url: finops/dext-finops.yml
- group: design
  href: https://artifacts.apis.io/dext/rules/dext-rules.yml
  title: ''
  type: Spectral
  url: rules/dext-rules.yml
- group: design
  href: https://artifacts.apis.io/dext/vocabulary/dext-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dext-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/dext/hosts/dext-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dext-hosts.yml
- group: build
  href: https://artifacts.apis.io/dext/integrations/dext-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dext-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dext/vendors/dext-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dext-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://dext.com/us/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://dext.com/us/resources/whats-new
- group: commercial
  href: https://artifacts.apis.io/dext/plans/dext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dext-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dext/overlays/dext-data-health-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dext-data-health-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dext/security/dext-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dext-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://dext.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.dext.com/en/articles/272702-data-health-insights-api
- group: docs
  title: ''
  type: APIReference
  url: https://help.dext.com/en/articles/272702-data-health-insights-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.dext.com/en/articles/272702-data-health-insights-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.dext.com/
- group: operate
  title: ''
  type: Support
  url: https://help.dext.com/
- group: company
  title: ''
  type: Blog
  url: https://dext.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://dext.com/en/business/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dext.com/us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dext.com/us/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.dext.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dext
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dext.com/
- group: auth
  title: ''
  type: Security
  url: https://dext.com/us/security
- group: auth
  title: ''
  type: Compliance
  url: https://dext.com/us/security
- group: agent
  href: https://artifacts.apis.io/dext/llms/dext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dext-llms.txt
- group: auth
  href: https://artifacts.apis.io/dext/authentication/dext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dext-authentication.yml
- group: operate
  href: https://artifacts.apis.io/dext/rate-limits/dext-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dext-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dext/conventions/dext-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dext-conventions.yml
- group: design
  href: https://artifacts.apis.io/dext/lifecycle/dext-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dext-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dext/errors/dext-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dext-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dext/conformance/dext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dext-conformance.yml
- group: design
  href: https://artifacts.apis.io/dext/data-model/dext-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dext-data-model.yml
- group: agent
  href: https://artifacts.apis.io/dext/mcp/dext-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dext-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dext/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/dext/openapi/_original/dext-data-health-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/dext-data-health-openapi.yml
- group: auth
  href: https://artifacts.apis.io/dext/security/dext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dext-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dext/security/dext-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dext-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/dext/terms/dext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dext/privacy/dext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dext/compliance/dext-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dext-compliance.yml
- group: other
  href: https://artifacts.apis.io/dext/eligibility/dext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dext-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dext/data-license/dext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dext-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dext.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://help.dext.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Dext is bookkeeping automation software for businesses, accountants and bookkeepers (formerly Receipt Bank / Dext Precision / Dext Commerce). It captures receipts, invoices and bank statements, extracts and validates the data with high accuracy, and publishes it into accounting software such as Xero, QuickBooks, Sage, Zoho and MYOB. Dext serves over 700,000 customers worldwide across the UK, US, Canada, Australia, France and South Africa. For accounting practices, Dext exposes a read-only Data Health & Insights REST API that returns client data-health metrics and rolling activity statistics, authenticated with practice-scoped bearer tokens and rate limited to 60 requests per minute.
finops:
- has_sources: true
  method: derived
  name: Dext Finops
  primary_unit: add-on
  service_category: ''
  slug: dext-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dext.png
json_schemas:
- name: ActivityStats
  property_count: 0
  slug: dext-activity-stats
- name: ClientDetail
  property_count: 0
  slug: dext-client-detail
- name: ClientSummary
  property_count: 0
  slug: dext-client-summary
layout: provider
modified: '2026-07-18'
name: Dext
nav: Providers
network: true
overview: 'Dext publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Clients API. Tagged areas include Company, Accounting, Bookkeeping, Receipts, and Expense Management.


  The Dext catalog on APIs.io includes 1 Spectral governance ruleset.


  Dext''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Dext Plans Pricing
  plan_count: 9
  slug: dext-plans-pricing
- name: Dext Price Estimates
  plan_count: 0
  slug: dext-price-estimates
random_paper: 37
rate_limits:
- limit_count: 1
  name: Dext Rate Limits
  slug: dext-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Dext API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: dext-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    base: 64.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.87
  coverage:
    artifact_dirs: 45
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 35.6
    contract_quality: 61.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dext/dext-2026-07-25T211838.png
security:
- kind: authentication
  name: Dext Authentication
  slug: dext-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dext Domain Security
  slug: dext-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dext Vulnerability Disclosure
  slug: dext-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Dext Trust Center
  slug: dext-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
skill_count: 3
skills:
- name: dext-api
  slug: dext-api-skill
  url: https://artifacts.apis.io/dext/skills/dext-api-skill.md
- name: pull-client-data-health-and-activity-stats-from-dext
  slug: dext-client-data-health
  url: https://artifacts.apis.io/dext/skills/dext-client-data-health.md
- name: data-health
  slug: dext-data-health
  url: https://artifacts.apis.io/dext/skills/dext-data-health.md
slug: dext
tags:
- Company
- Accounting
- Bookkeeping
- Receipts
- Expense Management
- Financial Automation
- Data Health
- OCR
website: https://dext.com/
---
