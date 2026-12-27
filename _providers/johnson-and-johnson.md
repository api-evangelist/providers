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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Johnson & Johnson Agentic Access
  operation_count: 3
  slug: johnson-and-johnson-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.lifescan.com
  baseurl_source: declared
  description: Manage connected glucose monitoring devices.
  name: Johnson & Johnson Devices API
  slug: johnson-and-johnson-devices-api
- baseURL: https://api.lifescan.com
  baseurl_source: declared
  description: Manage and retrieve blood glucose reading data.
  name: Johnson & Johnson Glucose Readings API
  slug: johnson-and-johnson-glucose-readings-api
- baseURL: https://api.lifescan.com
  baseurl_source: declared
  description: Access patient profile and health information.
  name: Johnson & Johnson Patients API
  slug: johnson-and-johnson-patients-api
artifact_total: 14
collections:
- collection_type: open
  name: Johnson & Johnson LifeScan Devices API
  slug: open-johnson-and-johnson-devices-api
- collection_type: open
  name: Johnson & Johnson LifeScan Devices Glucose Readings API
  slug: open-johnson-and-johnson-glucose-readings-api
- collection_type: open
  name: Johnson & Johnson LifeScan API
  slug: open-johnson-and-johnson-lifescan-api
- collection_type: open
  name: Johnson & Johnson LifeScan Devices Patients API
  slug: open-johnson-and-johnson-patients-api
common:
- group: commercial
  href: https://artifacts.apis.io/johnson-and-johnson/plans/johnson-and-johnson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/johnson-and-johnson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/johnson-and-johnson/rate-limits/johnson-and-johnson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/johnson-and-johnson-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/johnson-and-johnson/finops/johnson-and-johnson-finops.yml
  title: ''
  type: FinOps
  url: finops/johnson-and-johnson-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.jnj.com/latest-news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jnj.com/latest-news.rss
- group: agent
  href: https://artifacts.apis.io/johnson-and-johnson/agentic-access/johnson-and-johnson-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/johnson-and-johnson-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/johnson-and-johnson/security/johnson-and-johnson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/johnson-and-johnson-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/johnson-and-johnson/authentication/johnson-and-johnson-authentication.yml
  title: ''
  type: Authentication
  url: authentication/johnson-and-johnson-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.jnj.com/
- group: start
  title: ''
  type: Portal
  url: https://github.com/johnsonandjohnson
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/johnsonandjohnson/appendMCP
created: '2026-03-21'
description: Johnson & Johnson is a multinational pharmaceutical and medical devices corporation. Operating today as Johnson & Johnson Innovative Medicine and MedTech, J&J has historically connected health platforms and APIs through subsidiaries such as LifeScan (OneTouch blood glucose monitoring), which was divested to Platinum Equity in 2018 and continues to operate the LifeScan developer portal referenced here. Consumer health brands (Tylenol, Listerine, Neutrogena, Band-Aid) were spun out as Kenvue in 2023 and are tracked in a separate kenvue index.
finops:
- has_sources: true
  method: generated
  name: Johnson & Johnson Finops
  primary_unit: ''
  service_category: Healthcare / Enterprise Integration
  slug: johnson-and-johnson-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/johnson-and-johnson.png
layout: provider
modified: '2026-10-06'
name: Johnson & Johnson
nav: Providers
network: true
overview: 'Johnson & Johnson publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Devices API, Glucose Readings API, and Patients API. Tagged areas include Healthcare, Medical Devices, Diabetes, Blood Glucose, and Pharmaceuticals.


  The Johnson & Johnson catalog on APIs.io includes 1 Spectral governance ruleset.


  Johnson & Johnson''s developer surface includes engineering blog, authentication, developer portal, and 8 more developer resources.'
plans:
- name: Johnson & Johnson Plans Pricing
  plan_count: 1
  slug: johnson-and-johnson-plans-pricing
press:
- date: ''
  title: 'J&J Uses AI Agents: 10 Ways to Use AI [In-Depth Analysis] ...'
  url: https://www.klover.ai/johnson-johnson-uses-ai-agents-10-ways-to-use-ai-in-depth-analysis-2025/
- date: ''
  title: Johnson & Johnson Advances Polyphonic™ AI Fund for ...
  url: https://www.jnjmedtech.com/en-US/news/press-releases/johnson-johnson-advances-polyphonic-ai-fund-surgery-data-driven-healthcar/
- date: ''
  title: 6 ways Johnson & Johnson is using AI to help advance ...
  url: https://www.jnj.com/innovation/artificial-intelligence-in-healthcare
- date: ''
  title: We're using AI and other innovative technology in new ...
  url: https://www.facebook.com/jnj/posts/were-using-ai-and-other-innovative-technology-in-new-ways-to-advance-healthcaref/1761545181191612/
- date: ''
  title: JNJ Innovation - News & Events
  url: https://jnjinnovation.com/news
random_paper: 11
rate_limits:
- limit_count: 1
  name: Johnson & Johnson Rate Limits
  slug: johnson-and-johnson-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Johnson & Johnson API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: johnson-and-johnson-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 29.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 38.8
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/johnson-and-johnson/johnson-and-johnson-2026-06-20T183753.png
security:
- kind: authentication
  name: Johnson & Johnson Authentication
  slug: johnson-and-johnson-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Johnson & Johnson Domain Security
  slug: johnson-and-johnson-domain-security
  summary_line: TLSv1.3 · DMARC
slug: johnson-and-johnson
tags:
- Healthcare
- Medical Devices
- Diabetes
- Blood Glucose
- Pharmaceuticals
- Fortune 100
website: https://www.jnj.com/
---
