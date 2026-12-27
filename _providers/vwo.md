---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: VWO Agentic Access
  operation_count: 12
  slug: vwo-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: VWO Data API exposes account data, campaign and goal configuration, reporting, and segmentation across the VWO experimentation platform.
  name: VWO Data API
  slug: vwo-data-api
- baseURL: https://app.vwo.com/api/v2
  baseurl_source: declared
  description: A/B, split, and personalization campaigns.
  name: VWO Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List campaigns in an account
    question: Which campaigns are running in my VWO account?
  - id: createCampaign
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: getCampaign
    intent: Get a campaign's details
    question: What are the settings of one campaign?
  - id: updateCampaign
    intent: Update a campaign
    question: How do I change a campaign's settings?
  phrasing_ops: 4
  slug: vwo-campaigns-api
- baseURL: https://app.vwo.com/api/v2
  baseurl_source: declared
  description: Feature management (FME) feature flags and rules.
  name: VWO Feature Flags API
  phrasing_intents:
  - id: listFeatureFlags
    intent: List feature flags in a workspace
    question: Which feature flags are defined in my VWO workspace?
  - id: createFeatureFlag
    intent: Create a feature flag
    question: How do I add a new feature flag to a workspace?
  - id: getFeatureFlag
    intent: Get a feature flag
    question: What are the details of one feature flag?
  - id: updateFeatureFlag
    intent: Update a feature flag
    question: Can I change a feature flag's configuration after it's created?
  - id: deleteFeatureFlag
    intent: Delete a feature flag
    question: How do I remove a feature flag from a workspace?
  phrasing_ops: 5
  slug: vwo-feature-flags-api
- baseURL: https://app.vwo.com/api/v2
  baseurl_source: declared
  description: Metric and campaign reports.
  name: VWO Reports API
  phrasing_intents:
  - id: getMetricReports
    intent: Get insights metric reports
    question: How do I pull insights metrics for my account?
  phrasing_ops: 1
  slug: vwo-reports-api
- baseURL: https://app.vwo.com/api/v2
  baseurl_source: declared
  description: Websites configured under an account.
  name: VWO Websites API
  phrasing_intents:
  - id: listWebsites
    intent: List websites in an account
    question: Which websites are set up in my VWO account?
  - id: getWebsite
    intent: Get a website's details
    question: What are the details of one website in my account?
  phrasing_ops: 2
  slug: vwo-websites-api
artifact_total: 18
collections:
- collection_type: open
  name: VWO Data Campaigns API
  slug: open-vwo-campaigns-api
- collection_type: open
  name: VWO Data Campaigns Feature Flags API
  slug: open-vwo-feature-flags-api
- collection_type: open
  name: VWO Data Campaigns Reports API
  slug: open-vwo-reports-api
- collection_type: open
  name: VWO Data Campaigns Websites API
  slug: open-vwo-websites-api
- collection_type: open
  name: VWO Data API
  slug: open-vwo
common:
- group: other
  href: https://artifacts.apis.io/vwo/capabilities/vwo-capability-edges.yml
  title: VWO Business Capability Map
  type: CapabilityMap
  url: capabilities/vwo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vwo/agentic-access/vwo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vwo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vwo/security/vwo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vwo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vwo/security/vwo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vwo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vwo/authentication/vwo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vwo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wingify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vwo
- group: company
  title: ''
  type: Website
  url: https://vwo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.vwo.com/
- group: commercial
  href: https://artifacts.apis.io/vwo/plans/vwo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vwo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vwo/rate-limits/vwo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vwo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vwo/finops/vwo-finops.yml
  title: ''
  type: FinOps
  url: finops/vwo-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://vwo.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://vwo.com/blog/feed/
created: '2026-05-08'
description: VWO is a digital experience optimization platform offering A/B testing, personalization, feature management, behavior analytics, and insights.
finops:
- has_sources: true
  method: generated
  name: VWO Finops
  primary_unit: ''
  service_category: A/B Testing
  slug: vwo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vwo.png
layout: provider
modified: '2026-05-08'
name: VWO
nav: Providers
network: true
overview: 'VWO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Campaigns API, Feature Flags API, Reports API, and 2 more. Tagged areas include Experimentation, A/B Testing, Personalization, Conversion Optimization, and Feature Flags.


  The VWO catalog on APIs.io includes 1 Spectral governance ruleset.


  VWO''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: VWO Plans Pricing
  plan_count: 1
  slug: vwo-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: VWO Rate Limits
  slug: vwo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: VWO API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: vwo-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.2
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vwo/vwo-2026-06-20T201152.png
security:
- kind: authentication
  name: VWO Authentication
  slug: vwo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: VWO Domain Security
  slug: vwo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VWO Vulnerability Disclosure
  slug: vwo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vwo
tags:
- Experimentation
- A/B Testing
- Personalization
- Conversion Optimization
- Feature Flags
website: https://vwo.com/
---
