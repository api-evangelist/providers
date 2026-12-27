---
access_model:
  confidence: high
  label: Customer-only API, keys issued by support ticket
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - plans
  - probe
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Choozle Agentic Access
  operation_count: 3
  slug: choozle-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 3
apis:
- baseURL: https://app.choozle.com/api
  baseurl_source: declared
  description: The token exchange. POST an API profile email, an ISO 8601 timestamp within five minutes of server time, and an HMAC-SHA256 hex signature to receive a token valid two hours. One operation, the API's o
  name: Choozle Authorization API
  phrasing_intents:
  - id: getAuthorizationToken
    intent: Get an API authorization token
    question: How do I get an API token to call Choozle?
  phrasing_ops: 1
  slug: choozle-authorization-api
- baseURL: https://app.choozle.com/api
  baseurl_source: declared
  description: Account structure and campaign performance reporting.
  name: Choozle Reporting API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts, campaigns and ad groups
    question: Which Choozle accounts can my API token reach?
  - id: getReports
    intent: Get daily performance reports
    question: How do I pull daily performance reports for an account?
  phrasing_ops: 2
  slug: choozle-reporting-api
artifact_total: 19
collections:
- collection_type: open
  name: Choozle Reporting Accounts API
  slug: open-choozle-accounts-api
- collection_type: open
  name: Choozle Reporting Authorization API
  slug: open-choozle-authorization-api
- collection_type: open
  name: Choozle Reporting Reports API
  slug: open-choozle-reports-api
common:
- group: other
  href: https://artifacts.apis.io/choozle/capabilities/choozle-capability-edges.yml
  title: Choozle Business Capability Map
  type: CapabilityMap
  url: capabilities/choozle-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/choozle/overlays/choozle-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/choozle-accounts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/choozle/overlays/choozle-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/choozle-reports-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/choozle/openapi/_original/openapi.yml
  title: Choozle Outbound Reporting API (full)
  type: OpenAPI
  url: openapi/_original/openapi.yml
- group: agent
  href: https://artifacts.apis.io/choozle/agentic-access/choozle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/choozle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/choozle/security/choozle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choozle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/choozle/authentication/choozle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/choozle-authentication.yml
- group: design
  href: https://artifacts.apis.io/choozle/conventions/choozle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/choozle-conventions.yml
- group: design
  href: https://artifacts.apis.io/choozle/errors/choozle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/choozle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/choozle/lifecycle/choozle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/choozle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/choozle/conformance/choozle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/choozle-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://choozle.com/data-processing-agreement/
- group: design
  href: https://artifacts.apis.io/choozle/data-model/choozle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/choozle-data-model.yml
- group: build
  href: https://artifacts.apis.io/choozle/packages/choozle-packages.yml
  title: ''
  type: Packages
  url: packages/choozle-packages.yml
- group: agent
  href: https://artifacts.apis.io/choozle/llms/choozle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/choozle-llms.txt
- group: agent
  href: https://artifacts.apis.io/choozle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/choozle/vocabulary/vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/vocabulary.json
- group: design
  href: https://artifacts.apis.io/choozle/json-ld/jsonld.json
  title: ''
  type: JSONLD
  url: json-ld/jsonld.json
- group: design
  href: https://artifacts.apis.io/choozle/rules/choozle-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/choozle-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/choozle/plans/choozle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/choozle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/choozle/rate-limits/choozle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/choozle-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/choozle/refs/heads/main/finops/finops.md
- group: company
  title: ''
  type: Website
  url: https://choozle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.choozle.com/
- group: docs
  title: ''
  type: APIReference
  url: https://app.choozle.com/apidoc/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.choozle.com/connecting-to-choozles-reporting-api
- group: operate
  title: ''
  type: Support
  url: https://help.choozle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/choozle
- group: company
  title: ''
  type: Blog
  url: https://choozle.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://choozle.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://choozle.com/managed-self-service/
- group: start
  title: ''
  type: Login
  url: https://app.choozle.com/users/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://choozle.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://choozle.com/privacy-policy/
- group: other
  title: ''
  type: Platform
  url: https://choozle.com/the-platform/
- group: commercial
  href: https://artifacts.apis.io/choozle/terms/choozle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/choozle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/choozle/privacy/choozle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/choozle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/choozle/eligibility/choozle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/choozle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/choozle/ai-preferences/choozle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/choozle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/choozle/data-license/choozle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/choozle-data-license.yml
created: '2026-06-13'
description: 'Choozle is a Denver-based self-service demand-side platform (DSP) for programmatic digital advertising across Display, Connected TV, Video, Audio, Native, DOOH, Search and Social, with buying routed through The Trade Desk and Amazon DSP. Its public developer surface is a single read-only product, the Choozle Outbound Reporting API: three operations that exchange an HMAC-SHA256 signature for a two-hour token, return the account/campaign/ad group tree, and return daily per-ad-group performance rows. Campaign, audience, creative and deal management are performed in the web application only — no public API writes to them. Keys are issued by support ticket rather than self-service.'
examples:
- key_count: 5
  name: Get Reports
  slug: get-reports
- key_count: 5
  name: Get Token
  slug: get-token
- key_count: 5
  name: List Accounts
  slug: list-accounts
finops:
- has_sources: true
  method: derived
  name: Choozle Finops
  primary_unit: ''
  service_category: ''
  slug: choozle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/choozle.png
json_schemas:
- name: AuthorizationRequest
  property_count: 3
  slug: authorization-request
- name: ReportRow
  property_count: 17
  slug: report-row
layout: provider
modified: '2026-08-13'
name: Choozle
nav: Providers
network: true
overview: 'Choozle publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authorization API and Reporting API. Tagged areas include Digital Advertising, Programmatic Advertising, DSP, Advertising Reporting, and Campaign Reporting.


  The Choozle catalog on APIs.io includes 1 Spectral governance ruleset.


  Choozle''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Choozle Plans Pricing
  plan_count: 2
  slug: choozle-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Choozle Rate Limits
  slug: choozle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Choozle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: choozle-jsonschema-spectral-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 41.7
    contract_quality: 65.3
    developer_ergonomics: 48.3
    discoverability: 78.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/choozle/choozle-2026-06-20T174326.png
security:
- kind: authentication
  name: Choozle Authentication
  slug: choozle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Choozle Domain Security
  slug: choozle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Authenticate to the Choozle Reporting API
  slug: choozle-authenticate
  url: https://artifacts.apis.io/choozle/skills/choozle-authenticate.md
- name: Pull Choozle campaign performance
  slug: choozle-pull-campaign-performance
  url: https://artifacts.apis.io/choozle/skills/choozle-pull-campaign-performance.md
slug: choozle
tags:
- Digital Advertising
- Programmatic Advertising
- DSP
- Advertising Reporting
- Campaign Reporting
- Display Advertising
- Connected TV
- CTV
- Video Advertising
- Native Advertising
- Digital Out Of Home
- Reporting
- Real-Time Bidding
- RTB
- AdTech
website: https://choozle.com/
---
