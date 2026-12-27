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
    openapi_examples: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Jones Lang LaSalle Agentic Access
  operation_count: 5
  slug: jones-lang-lasalle-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://am-ce98c.corrigo.com/api/v1
  baseurl_source: declared
  description: Track and manage facility assets and equipment.
  name: Jones Lang LaSalle Assets API
  slug: jones-lang-lasalle-assets-api
- baseURL: https://am-ce98c.corrigo.com/api/v1
  baseurl_source: declared
  description: Manage contacts including vendors and tenants.
  name: Jones Lang LaSalle Contacts API
  slug: jones-lang-lasalle-contacts-api
- baseURL: https://am-ce98c.corrigo.com/api/v1
  baseurl_source: declared
  description: Manage building and space locations.
  name: Jones Lang LaSalle Locations API
  slug: jones-lang-lasalle-locations-api
- baseURL: https://am-ce98c.corrigo.com/api/v1
  baseurl_source: declared
  description: Create and manage work orders for facility maintenance.
  name: Jones Lang LaSalle Work Orders API
  slug: jones-lang-lasalle-work-orders-api
artifact_total: 16
collections:
- collection_type: open
  name: JLL Corrigo Enterprise REST Assets API
  slug: open-jones-lang-lasalle-assets-api
- collection_type: open
  name: JLL Corrigo Enterprise REST Assets Contacts API
  slug: open-jones-lang-lasalle-contacts-api
- collection_type: open
  name: JLL Corrigo Enterprise REST API
  slug: open-jones-lang-lasalle-corrigo-rest-api
- collection_type: open
  name: JLL Corrigo Enterprise REST Assets Locations API
  slug: open-jones-lang-lasalle-locations-api
- collection_type: open
  name: JLL Corrigo Enterprise REST Assets Work Orders API
  slug: open-jones-lang-lasalle-work-orders-api
common:
- group: design
  href: https://artifacts.apis.io/jones-lang-lasalle/rules/jones-lang-lasalle-rules.yml
  title: ''
  type: Spectral
  url: rules/jones-lang-lasalle-rules.yml
- group: design
  href: https://artifacts.apis.io/jones-lang-lasalle/vocabulary/jones-lang-lasalle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jones-lang-lasalle-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/jones-lang-lasalle/changelog/jones-lang-lasalle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jones-lang-lasalle-changelog.yml
- group: design
  href: https://artifacts.apis.io/jones-lang-lasalle/conformance/jones-lang-lasalle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jones-lang-lasalle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jones-lang-lasalle/llms/jones-lang-lasalle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jones-lang-lasalle-llms.txt
- group: other
  href: https://artifacts.apis.io/jones-lang-lasalle/hosts/jones-lang-lasalle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jones-lang-lasalle-hosts.yml
- group: build
  href: https://artifacts.apis.io/jones-lang-lasalle/integrations/jones-lang-lasalle-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jones-lang-lasalle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jones-lang-lasalle/vendors/jones-lang-lasalle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jones-lang-lasalle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jll.com/en-us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jll.com/en-us/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.jll.com/en-us/newsroom
- group: commercial
  href: https://artifacts.apis.io/jones-lang-lasalle/plans/jones-lang-lasalle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jones-lang-lasalle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jones-lang-lasalle/rate-limits/jones-lang-lasalle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jones-lang-lasalle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jones-lang-lasalle/finops/jones-lang-lasalle-finops.yml
  title: ''
  type: FinOps
  url: finops/jones-lang-lasalle-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.jll.com/en-us/newsroom
- group: other
  href: https://artifacts.apis.io/jones-lang-lasalle/capabilities/jones-lang-lasalle-capability-edges.yml
  title: Jones Lang LaSalle Business Capability Map
  type: X-CapabilityMap
  url: capabilities/jones-lang-lasalle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jones-lang-lasalle/agentic-access/jones-lang-lasalle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jones-lang-lasalle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jones-lang-lasalle/security/jones-lang-lasalle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jones-lang-lasalle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jones-lang-lasalle/authentication/jones-lang-lasalle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jones-lang-lasalle-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JLL-IT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jll
- group: company
  title: ''
  type: Website
  url: https://www.jll.com/
- group: other
  title: ''
  type: Developer
  url: https://developer.corrigo.com/
coverage:
  checked: '2026-12-20'
  detail: OpenAPI spec URLs returned bot challenges or 404, no machine‑readable contract found.
  evidence:
  - status: bot-challenge
    url: https://developer.corrigo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-21'
description: Jones Lang LaSalle Incorporated (JLL) is a global commercial real estate services company offering investment management, property management, and facility services. Through JLL Technologies (JLLT), the company delivers technology solutions including the Corrigo Enterprise platform for facility management with a REST API enabling integration with work order management, asset tracking, procurement, billing, and vendor management systems.
finops:
- has_sources: true
  method: generated
  name: Jones Lang LaSalle Finops
  primary_unit: ''
  service_category: Commercial Real Estate / Facility Management
  slug: jones-lang-lasalle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jones-lang-lasalle.png
layout: provider
modified: '2026-10-06'
name: Jones Lang LaSalle
nav: Providers
network: true
overview: 'Jones Lang LaSalle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Contacts API, Locations API, and 1 more. Tagged areas include Commercial Real Estate, Facility Management, Asset Management, Work Orders, and Fortune 500.


  The Jones Lang LaSalle catalog on APIs.io includes 1 Spectral governance ruleset.


  Jones Lang LaSalle''s developer surface includes changelog, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: Jones Lang LaSalle Plans Pricing
  plan_count: 1
  slug: jones-lang-lasalle-plans-pricing
press:
- date: ''
  title: JLL unveils first GPT model for commercial real estate
  url: https://www.prnewswire.com/news-releases/jll-unveils-first-gpt-model-for-commercial-real-estate-301890405.html
- date: ''
  title: Decode your building's story with JLL Azara, powered ...
  url: https://www.facebook.com/jll/posts/decode-your-buildings-story-with-jll-azara-powered-by-jll-falconreal-time-intell/1296376262523390/
- date: ''
  title: JLL Falcon kicks off new era of AI-powered CRE innovation
  url: https://ir.jll.com/news-releases/press-release-details/2024/JLL-Falcon-kicks-off-new-era-of-AI-powered-CRE-innovation/default.aspx
- date: ''
  title: Jones Lang LaSalle (JLL) Gains Analyst Confidence Amid ...
  url: https://finance.yahoo.com/news/jones-lang-lasalle-jll-gains-134305389.html
- date: ''
  title: JLL News and Press Releases
  url: https://www.prnewswire.com/news/jll/
random_paper: 25
rate_limits:
- limit_count: 1
  name: Jones Lang LaSalle Rate Limits
  slug: jones-lang-lasalle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Jones Lang LaSalle API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: jones-lang-lasalle-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jones-lang-lasalle/jones-lang-lasalle-2026-10-11T191024.png
security:
- kind: authentication
  name: Jones Lang LaSalle Authentication
  slug: jones-lang-lasalle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jones Lang LaSalle Domain Security
  slug: jones-lang-lasalle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jones-lang-lasalle
tags:
- Commercial Real Estate
- Facility Management
- Asset Management
- Work Orders
- Fortune 500
website: https://www.jll.com/
---
