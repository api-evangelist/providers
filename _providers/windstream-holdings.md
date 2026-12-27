---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.windstreamenterprise.com/'', ''status'': 301, ''note'': ''declared website redirects to https://solutions.uniti.com/ — a different registrable domain (windstreamenterprise.com -> uniti.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 4
  name: Windstream Holdings Agentic Access
  operation_count: 38
  slug: windstream-holdings-agentic-access
  summary_line: 38 operations · 16 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Agent state management
  name: Windstream Holdings Agents API
  slug: windstream-holdings-agents-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Auto-attendant configuration
  name: Windstream Holdings Auto Attendants API
  slug: windstream-holdings-auto-attendants-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Call management and control
  name: Windstream Holdings Calls API
  slug: windstream-holdings-calls-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Extension management
  name: Windstream Holdings Extensions API
  slug: windstream-holdings-extensions-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Product catalog operations
  name: Windstream Holdings Products API
  slug: windstream-holdings-products-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Role and permission management
  name: Windstream Holdings Roles API
  slug: windstream-holdings-roles-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: System-level operations
  name: Windstream Holdings System API
  slug: windstream-holdings-system-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: Tenant management and configuration
  name: Windstream Holdings Tenants API
  slug: windstream-holdings-tenants-api
- baseURL: https://webadmin.windstreamenterprise.com/api
  baseurl_source: declared
  description: User account management
  name: Windstream Holdings Users API
  slug: windstream-holdings-users-api
artifact_total: 33
collections:
- collection_type: open
  name: Windstream Enterprise Contact Center Services API
  slug: open-windstream-contact-center
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents API
  slug: open-windstream-holdings-agents-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents auto-attendants API
  slug: open-windstream-holdings-auto-attendants-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents calls API
  slug: open-windstream-holdings-calls-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents extensions API
  slug: open-windstream-holdings-extensions-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents products API
  slug: open-windstream-holdings-products-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents roles API
  slug: open-windstream-holdings-roles-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents system API
  slug: open-windstream-holdings-system-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents tenants API
  slug: open-windstream-holdings-tenants-api
- collection_type: open
  name: Windstream Enterprise Contact Center Services agents users API
  slug: open-windstream-holdings-users-api
- collection_type: open
  name: Windstream Enterprise Voice API
  slug: open-windstream-voice
common:
- group: commercial
  href: https://artifacts.apis.io/windstream-holdings/plans/windstream-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/windstream-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/windstream-holdings/rate-limits/windstream-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/windstream-holdings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/windstream-holdings/finops/windstream-holdings-finops.yml
  title: ''
  type: FinOps
  url: finops/windstream-holdings-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://solutions.uniti.com/blog
- group: other
  href: https://artifacts.apis.io/windstream-holdings/capabilities/windstream-holdings-capability-edges.yml
  title: Windstream Holdings Business Capability Map
  type: CapabilityMap
  url: capabilities/windstream-holdings-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/windstream-holdings/agentic-access/windstream-holdings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/windstream-holdings-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/windstream-holdings/security/windstream-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windstream-holdings-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/windstream-holdings/authentication/windstream-holdings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/windstream-holdings-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.windstreamenterprise.com/
- group: start
  title: ''
  type: Portal
  url: https://api.solutions.uniti.com/
- group: other
  title: ''
  type: DeveloperHub
  url: https://solutions.uniti.com/developer-hub
- group: other
  title: ''
  type: APIMarketplace
  url: https://api.solutions.uniti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.solutions.uniti.com/
- group: build
  title: ''
  type: SalesforcIntegration
  url: https://solutions.uniti.com/developer-hub/app-gallery/salesforce-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/windstream-enterprise
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/windstream-holdings/refs/heads/main/json-ld/windstream-holdings-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/windstream-holdings/refs/heads/main/vocabulary/windstream-holdings-vocabulary.yml
created: '2026-05-03'
description: Windstream Holdings is a leading provider of advanced network communications and technology solutions including managed services, cloud computing, and broadband to consumers and businesses across the United States. The company operates the Kinetic broadband brand for consumer and small business customers and Windstream Enterprise (now Uniti Solutions) for business customers, offering SD-WAN, UCaaS, OfficeSuite UC, contact center services, and high-capacity network transport. Windstream delivers voice, data, and managed networking solutions to more than 18 states with over 2.1 million fiber-to-the-premise passings.
examples:
- key_count: 6
  name: Windstream List Calls Example
  slug: windstream-list-calls-example
- key_count: 6
  name: Windstream Make Call Example
  slug: windstream-make-call-example
finops:
- has_sources: false
  method: generated
  name: Windstream Holdings Finops
  primary_unit: request
  service_category: API
  slug: windstream-holdings-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/windstream-holdings.png
json_schemas:
- name: Call
  property_count: 8
  slug: windstream-call
- name: Extension
  property_count: 6
  slug: windstream-extension
jsonld:
- class_count: 14
  name: Windstream Holdings Context
  property_count: 13
  slug: windstream-holdings-context
layout: provider
modified: '2026-10-06'
name: Windstream Holdings
nav: Providers
network: true
overview: 'Windstream Holdings publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Auto Attendants API, Calls API, and 6 more. Tagged areas include Broadband, Contact Center, Managed Service, Network Communications, and SD-WAN.


  The Windstream Holdings catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Windstream Holdings'' developer surface includes engineering blog, authentication, developer portal, documentation, and 13 more developer resources.'
plans:
- name: Windstream Holdings Plans Pricing
  plan_count: 3
  slug: windstream-holdings-plans-pricing
press:
- date: ''
  title: Windstream Enterprise and Talkdesk Partner to Deliver AI- ...
  url: https://news.windstream.com/news/news-details/2023/Windstream-Enterprise-and-Talkdesk-Partner-to-Deliver-AI-Powered-CCaaS-Solution/default.aspx
- date: ''
  title: Windstream Enterprise Launches Talkdesk Express for ...
  url: https://www.businesswire.com/news/home/20241118364771/en/Windstream-Enterprise-Launches-Talkdesk-Express-for-Small-and-Midsized-Businesses
- date: ''
  title: F-Secure, Windstream, and Actiontec win broadband marketing ...
  url: https://www.pressreleasepoint.com/f-secure-windstream-and-actiontec-win-broadband-marketing-award-connected-home-security-offering?lang=es
- date: ''
  title: Uniti Group completes the merger with Windstream Holdings II ...
  url: https://news.mergerlinks.com/daily-review/uniti-group-completes-the-merger-with-windstream-holdings-ii-in-a-$-13-4bn-deal
- date: ''
  title: Windstream Enterprise and Amazon Web Services ...
  url: https://news.windstream.com/news/news-details/2023/Windstream-Enterprise-and-Amazon-Web-Services-Advance-the-Virtual-Meeting-Experience-for-Businesses/default.aspx
random_paper: 27
rate_limits:
- limit_count: 5
  name: Windstream Holdings Rate Limits
  slug: windstream-holdings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Windstream Holdings — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: windstream-holdings-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Windstream Holdings API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 2
  slug: windstream-holdings-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 20.4
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.48
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 64.2
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/windstream-holdings/windstream-holdings-2026-06-20T201507.png
security:
- kind: authentication
  name: Windstream Holdings Authentication
  slug: windstream-holdings-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Windstream Holdings Domain Security
  slug: windstream-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: windstream-holdings
tags:
- Broadband
- Contact Center
- Managed Service
- Network Communications
- SD-WAN
- Telecommunications
- UCaaS
- Unified Communications
- Fortune 500
website: https://www.windstreamenterprise.com/
---
