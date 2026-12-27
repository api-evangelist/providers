---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SoSafe Agentic Access
  operation_count: 10
  slug: sosafe-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://connect.sosafe.de
  baseurl_source: declared
  description: Collect analytics data
  name: SoSafe Analytics API
  slug: sosafe-analytics-api
- baseURL: https://connect.sosafe.de
  baseurl_source: declared
  description: 'Our system uses a hybrid token-based authentication model to ensure both security and performance: a **long-lived API key** controls access, and **short-lived JWT** session tokens are used for statele'
  name: SoSafe Authentication API
  slug: sosafe-authentication-api
- baseURL: https://connect.sosafe.de
  baseurl_source: declared
  description: Retrieve data related to campaigns that can be used for filtering
  name: SoSafe eLearning Campaigns API
  slug: sosafe-elearning-campaigns-api
- baseURL: https://connect.sosafe.de
  baseurl_source: declared
  description: Retrieve eLearning analytics data
  name: SoSafe Learning API
  slug: sosafe-learning-api
- baseURL: https://connect.sosafe.de
  baseurl_source: declared
  description: Retrieve data related to phishing campaigns
  name: SoSafe Phishing simulation API
  slug: sosafe-phishing-simulation-api
- baseURL: https://connect.sosafe.de
  baseurl_source: declared
  description: Retrieve user data
  name: SoSafe Users API
  slug: sosafe-users-api
artifact_total: 23
common:
- group: build
  href: https://artifacts.apis.io/sosafe/integrations/sosafe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sosafe-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/sosafe/agentic-access/sosafe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sosafe-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sosafe/plans/sosafe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sosafe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sosafe/rules/sosafe-rules.yml
  title: ''
  type: Spectral
  url: rules/sosafe-rules.yml
- group: design
  href: https://artifacts.apis.io/sosafe/json-ld/sosafe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sosafe-context.jsonld
- group: design
  href: https://artifacts.apis.io/sosafe/vocabulary/sosafe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sosafe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sosafe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sosafe/data-model/sosafe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sosafe-data-model.yml
- group: design
  href: https://artifacts.apis.io/sosafe/conventions/sosafe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sosafe-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sosafe-awareness.com/
- group: operate
  href: https://artifacts.apis.io/sosafe/lifecycle/sosafe-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sosafe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sosafe/lifecycle/sosafe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sosafe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sosafe/errors/sosafe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sosafe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sosafe/conformance/sosafe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sosafe-conformance.yml
- group: other
  href: https://artifacts.apis.io/sosafe/overlays/sosafe-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sosafe-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sosafe/llms/sosafe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sosafe-llms.txt
- group: auth
  href: https://artifacts.apis.io/sosafe/well-known/sosafe-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sosafe-community-security.txt
- group: auth
  href: https://artifacts.apis.io/sosafe/well-known/sosafe-aura-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sosafe-aura-security.txt
- group: agent
  href: https://artifacts.apis.io/sosafe/well-known/sosafe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sosafe-well-known.yml
- group: other
  href: https://artifacts.apis.io/sosafe/hosts/sosafe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sosafe-hosts.yml
- group: other
  href: https://artifacts.apis.io/sosafe/vendors/sosafe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sosafe-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sosafe/authentication/sosafe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sosafe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sosafe/security/sosafe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sosafe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sosafe/security/sosafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sosafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sosafe-awareness.com/
- group: company
  title: ''
  type: Blog
  url: https://sosafe-awareness.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://sosafe-awareness.com/resources/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://sosafe-awareness.com/product-demo/
- group: company
  title: ''
  type: Newsroom
  url: https://sosafe-awareness.com/company/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://sosafe-awareness.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://sosafe-awareness.com/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sosafe-awareness.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sosafe-awareness.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sosafe.de/
- group: operate
  title: ''
  type: Support
  url: https://support.sosafe.de/
- group: operate
  title: ''
  type: Community
  url: https://community.sosafe-awareness.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sosafe-cyber-security/
created: '2026-12-22'
description: SoSafe (legal entity SoSafe SE, Cologne, Germany) is a security awareness and human risk management company. Its behavioural science-based platform delivers gamified e-learning, phishing simulations and its Sofie security assistant to help organisations train employees, measure human cyber risk and build a lasting security culture, with integrations into identity and collaboration tools and a partner programme for MSPs.
image: https://sosafe-awareness.com/sosafe-files/uploads/2024/04/Thumbnail_SoSafe.jpg
json_schemas:
- name: AnalyticsElearningCampaign
  property_count: 26
  slug: sosafe-analytics-elearning-campaign
- name: AnalyticsElearningCampaignV2
  property_count: 40
  slug: sosafe-analytics-elearning-campaign-v2
- name: AnalyticsSimulationCampaignV2
  property_count: 24
  slug: sosafe-analytics-simulation-campaign-v2
- name: ElearningQueryParamV2
  property_count: 7
  slug: sosafe-elearning-query-param-v2
- name: PhishingSimulation
  property_count: 23
  slug: sosafe-phishing-simulation
- name: SimulationRequestParamV2
  property_count: 7
  slug: sosafe-simulation-request-param-v2
jsonld:
- class_count: 20
  name: Sosafe Context
  property_count: 117
  slug: sosafe-context
layout: provider
modified: '2026-12-24'
name: SoSafe
nav: Providers
network: true
overview: 'SoSafe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Authentication API, eLearning Campaigns API, and 3 more. Tagged areas include Company, Cybersecurity, Security Awareness, Human Risk Management, and Phishing Simulation.


  The SoSafe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoSafe''s developer surface includes authentication, engineering blog, documentation, getting-started guide, pricing, support, and 31 more developer resources.'
plans:
- name: SoSafe Plans Pricing
  plan_count: 1
  slug: sosafe-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: SoSafe Rate Limits
  slug: sosafe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SoSafe API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: sosafe-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SoSafe Authentication
  slug: sosafe-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SoSafe Domain Security
  slug: sosafe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SoSafe Trust Center
  slug: sosafe-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: sosafe-elearning-analytics
  slug: sosafe-elearning-analytics
  url: https://artifacts.apis.io/sosafe/skills/sosafe-elearning-analytics.md
- name: sosafe-phishing-simulation-analytics
  slug: sosafe-phishing-simulation-analytics
  url: https://artifacts.apis.io/sosafe/skills/sosafe-phishing-simulation-analytics.md
- name: sosafe-user-directory
  slug: sosafe-user-directory
  url: https://artifacts.apis.io/sosafe/skills/sosafe-user-directory.md
slug: sosafe
tags:
- Company
- Cybersecurity
- Security Awareness
- Human Risk Management
- Phishing Simulation
- E-Learning
- Germany
website: https://sosafe-awareness.com/
---
