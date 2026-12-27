---
access_model:
  confidence: high
  label: Public API, unpublished pricing
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://api.whisperr.net/openapi.json
  - https://docs.whisperr.net/api/overview/
  - https://whisperr.net/get-access
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The Dashboard API from Whisperr, Inc. — 23 operation(s) for dashboard.
  name: Whisperr, Inc. Dashboard API
  slug: whisperr-inc-dashboard-api
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The Decisioning API from Whisperr, Inc. — 1 operation(s) for decisioning.
  name: Whisperr, Inc. Decisioning API
  slug: whisperr-inc-decisioning-api
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The Delivery API from Whisperr, Inc. — 14 operation(s) for delivery.
  name: Whisperr, Inc. Delivery API
  slug: whisperr-inc-delivery-api
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The Ingestion API from Whisperr, Inc. — 2 operation(s) for ingestion.
  name: Whisperr, Inc. Ingestion API
  slug: whisperr-inc-ingestion-api
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The Internal API from Whisperr, Inc. — 1 operation(s) for internal.
  name: Whisperr, Inc. Internal API
  slug: whisperr-inc-internal-api
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The System API from Whisperr, Inc. — 2 operation(s) for system.
  name: Whisperr, Inc. System API
  slug: whisperr-inc-system-api
- baseURL: https://api.whisperr.net
  baseurl_source: declared
  description: The Users API from Whisperr, Inc. — 3 operation(s) for users.
  name: Whisperr, Inc. Users API
  slug: whisperr-inc-users-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/whisperr-inc/mcp/whisperr-inc-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/whisperr-inc-hosted-mcp.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://whisperr.net/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/whisperr-inc/capabilities/whisperr-inc-capability-edges.yml
  title: Whisperr Business Capability Map
  type: CapabilityMap
  url: capabilities/whisperr-inc-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/WhisperrAI/whisperr-spec/blob/main/LICENSE
- group: docs
  href: https://artifacts.apis.io/whisperr-inc/openapi/_original/whisperr-inc-runtime-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/whisperr-inc-runtime-openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.whisperr.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whisperr.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.whisperr.net/api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.whisperr.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WhisperrAI
- group: auth
  href: https://artifacts.apis.io/whisperr-inc/authentication/whisperr-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whisperr-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/whisperr-inc/conventions/whisperr-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whisperr-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/whisperr-inc/conventions/whisperr-inc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whisperr-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/whisperr-inc/errors/whisperr-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whisperr-inc-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/whisperr-inc/rate-limits/whisperr-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whisperr-inc-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/whisperr-inc/data-model/whisperr-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whisperr-inc-data-model.yml
- group: other
  href: https://artifacts.apis.io/whisperr-inc/overlays/whisperr-inc-runtime-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whisperr-inc-runtime-overlay.yaml
- group: design
  href: https://artifacts.apis.io/whisperr-inc/conformance/whisperr-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whisperr-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/whisperr-inc/lifecycle/whisperr-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whisperr-inc-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/whisperr-inc/packages/whisperr-inc-packages.yml
  title: ''
  type: Packages
  url: packages/whisperr-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/whisperr-inc/packages/whisperr-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/whisperr-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/whisperr-inc/cli/whisperr-inc-cli.yml
  title: ''
  type: CLI
  url: cli/whisperr-inc-cli.yml
- group: agent
  href: https://artifacts.apis.io/whisperr-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/whisperr-inc/llms/whisperr-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whisperr-inc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/whisperr-inc/plans/whisperr-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whisperr-inc-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/whisperr-inc/security/whisperr-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whisperr-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whisperr.net
- group: company
  title: ''
  type: Blog
  url: https://whisperr.net/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whisperr.net/terms
- group: start
  title: ''
  type: SignUp
  url: https://whisperr.net/get-access
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/whisperrai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whisperrai
- group: commercial
  href: https://artifacts.apis.io/whisperr-inc/terms/whisperr-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whisperr-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whisperr-inc/eligibility/whisperr-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whisperr-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/whisperr-inc/ai-preferences/whisperr-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/whisperr-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/whisperr-inc/data-license/whisperr-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whisperr-inc-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whisperrai/whisperr-agent-kit
created: '2026-07-17'
description: 'Whisperr, Inc. builds an autonomous customer-retention platform that detects churn risk and acts on it automatically, without a lifecycle marketing team operating campaigns. Whisperr combines behavioral intelligence, autonomous decisioning, and AI-generated content to spot at-risk customers and deliver interventions in under ten seconds. It serves SaaS, DTC and subscription-commerce, and mobile-game businesses, and publishes churn calculators plus a voice retention agent (Whisperr Recall). Whisperr is a 500 Global portfolio company. It publishes a real developer surface: an OpenAPI 3.0.3 document served at https://api.whisperr.net/openapi.json, a documented three-endpoint ingestion API (track, batch, identify) authenticated with a publishable wrk_ key, ten first-party SDKs spanning JavaScript, Python, PHP, .NET, Dart and Swift, an agentic integration CLI (npx @whisperr/wizard), and a public wire-contract repository whose executable conformance fixtures every SDK runs in CI.'
finops:
- has_sources: true
  method: derived
  name: Whisperr Finops
  primary_unit: ''
  service_category: ''
  slug: whisperr-inc-finops
  template: true
image: https://whisperr.net/whisperrlogo.png
json_schemas:
- name: Whisperr behavior conformance cases
  property_count: 4
  slug: whisperr-inc-behavior.schema
- name: Whisperr push-token conformance cases
  property_count: 4
  slug: whisperr-inc-push.schema
- name: Whisperr wire conformance cases
  property_count: 4
  slug: whisperr-inc-wire.schema
layout: provider
modified: '2026-10-06'
name: Whisperr
nav: Providers
network: true
overview: 'Whisperr publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Whisperr, Inc. Dashboard API, Whisperr, Inc. Decisioning API, Whisperr, Inc. Delivery API, and 4 more. Tagged areas include Company, Customer Retention, Churn, Marketing Automation, and Artificial Intelligence.


  The Whisperr catalog on APIs.io includes 1 Spectral governance ruleset.


  Whisperr''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, engineering blog, signup flow, and 30 more developer resources.'
plans:
- name: Whisperr Plans Pricing
  plan_count: 0
  slug: whisperr-inc-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Whisperr Rate Limits
  slug: whisperr-inc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Whisperr API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 12
  slug: whisperr-inc-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 15.1
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 44.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.51
  coverage:
    artifact_dirs: 37
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 48.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/whisperr-inc/whisperr-inc-2026-09-02T170705.png
security:
- kind: authentication
  name: Whisperr Authentication
  slug: whisperr-inc-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Whisperr Domain Security
  slug: whisperr-inc-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: whisperr-identify-users-and-consent
  slug: whisperr-inc-identify-users-and-consent
  url: https://artifacts.apis.io/whisperr-inc/skills/whisperr-inc-identify-users-and-consent.md
- name: whisperr-preview-retention-decision
  slug: whisperr-inc-preview-retention-decision
  url: https://artifacts.apis.io/whisperr-inc/skills/whisperr-inc-preview-retention-decision.md
- name: whisperr-track-churn-signals
  slug: whisperr-inc-track-churn-signals
  url: https://artifacts.apis.io/whisperr-inc/skills/whisperr-inc-track-churn-signals.md
slug: whisperr-inc
tags:
- Company
- Customer Retention
- Churn
- Marketing Automation
- Artificial Intelligence
- Software-as-a-Service
- Subscription
- Customer Engagement
- Event Ingestion
- Analytics
- Customer Data
- Email Delivery
- Agents
website: https://whisperr.net
---
