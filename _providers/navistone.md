---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: NaviStone Agentic Access
  operation_count: 36
  slug: navistone-agentic-access
  summary_line: 36 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: API information and endpoints
  name: NaviStone API Info API
  slug: navistone-api-info-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Campaign management
  name: NaviStone Campaigns API
  slug: navistone-campaigns-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Client management
  name: NaviStone Clients API
  slug: navistone-clients-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Domain management
  name: NaviStone Domains API
  slug: navistone-domains-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Geographic targeting
  name: NaviStone Geo Targeting API
  slug: navistone-geo-targeting-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Health checks
  name: NaviStone Health API
  slug: navistone-health-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Output tracking
  name: NaviStone Output API
  slug: navistone-output-api
- baseURL: https://docs.navistone.com
  baseurl_source: declared
  description: Audience segments
  name: NaviStone Segments API
  slug: navistone-segments-api
arazzos:
- description: Onboard a client, create a direct-mail campaign, add ZIP geo-targeting, and read output.
  name: NaviStone campaign launch
  slug: navistone-campaign-launch
artifact_total: 24
collections:
- collection_type: open
  name: Zazmic Platform API Info API
  slug: open-navistone-api-info-api
- collection_type: open
  name: Zazmic Platform API Info Campaigns API
  slug: open-navistone-campaigns-api
- collection_type: open
  name: Zazmic Platform API Info Clients API
  slug: open-navistone-clients-api
- collection_type: open
  name: Zazmic Platform API Info Domains API
  slug: open-navistone-domains-api
- collection_type: open
  name: Zazmic Platform API Info Geo Targeting API
  slug: open-navistone-geo-targeting-api
- collection_type: open
  name: Zazmic Platform API Info Health API
  slug: open-navistone-health-api
- collection_type: open
  name: Zazmic Platform API Info Output API
  slug: open-navistone-output-api
- collection_type: open
  name: Zazmic Platform API Info Segments API
  slug: open-navistone-segments-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.navistone.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/navistone/agentic-access/navistone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/navistone-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.navistone.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.navistone.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.navistone.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.navistone.com
- group: company
  title: ''
  type: Blog
  url: https://www.navistone.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.navistone.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navistone.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/navistone/authentication/navistone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/navistone-authentication.yml
- group: auth
  href: https://artifacts.apis.io/navistone/security/navistone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navistone-domain-security.yml
- group: design
  href: https://artifacts.apis.io/navistone/conventions/navistone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/navistone-conventions.yml
- group: design
  href: https://artifacts.apis.io/navistone/errors/navistone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/navistone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/navistone/data-model/navistone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/navistone-data-model.yml
- group: design
  href: https://artifacts.apis.io/navistone/conformance/navistone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navistone-conformance.yml
- group: design
  href: https://artifacts.apis.io/navistone/lifecycle/navistone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/navistone-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/navistone/mcp/navistone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/navistone-mcp.yml
- group: other
  href: https://artifacts.apis.io/navistone/overlays/navistone-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/navistone-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/navistone/llms/navistone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navistone-llms.txt
- group: agent
  href: https://artifacts.apis.io/navistone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/navistone/arazzo/navistone-campaign-launch.yml
  title: NaviStone campaign launch
  type: Arazzo
  url: arazzo/navistone-campaign-launch.yml
- group: build
  href: https://artifacts.apis.io/navistone/mcp/navistone-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/navistone-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/navistone/packages/navistone-packages.yml
  title: ''
  type: Packages
  url: packages/navistone-packages.yml
- group: commercial
  href: https://artifacts.apis.io/navistone/plans/navistone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/navistone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/navistone/rate-limits/navistone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/navistone-rate-limits.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.navistone.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/navistone
- group: other
  href: https://artifacts.apis.io/navistone/privacy/navistone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/navistone-privacy-policy.yml
created: '2026-07-17'
description: NaviStone is a direct-mail marketing technology company that turns first-party and "unknown" website audiences into addressable postcard campaigns for consumer brands. Its platform helps businesses prospect (lookalike audiences), retain (mailing customers who opt out of digital channels), and retarget (postcards that amplify campaign performance), claiming up to a 70% increase in return on marketing spend. NaviStone's platform API (implemented on the Zazmic platform and published at docs.navistone.com) manages clients, website domains, audience segments, campaigns tied to Modern Postcard creative IDs, ZIP-code and state geo-targeting, and output tracking, all secured with an X-API-Key header. NaviStone is backed by Bullpen Capital and works with brands including Sleep Number, Vitamix, and Hey Dude across retail, travel, beauty, apparel, and home services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/navistone.png
layout: provider
modified: '2026-10-06'
name: NaviStone
nav: Providers
network: true
overview: 'NaviStone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Info API, Campaigns API, Clients API, and 5 more. Tagged areas include Company, Marketing, Direct Mail, Advertising, and Customer Acquisition.


  The NaviStone catalog on APIs.io includes 1 Spectral governance ruleset.


  NaviStone''s developer surface includes documentation, API reference, engineering blog, signup flow, authentication, and 23 more developer resources.'
plans:
- name: NaviStone Plans Pricing
  plan_count: 0
  slug: navistone-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: NaviStone Rate Limits
  slug: navistone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: NaviStone API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: navistone-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 51.5
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/navistone/navistone-2026-08-07T184732.png
security:
- kind: authentication
  name: NaviStone Authentication
  slug: navistone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NaviStone Domain Security
  slug: navistone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Launch a NaviStone direct-mail campaign
  slug: navistone-launch-campaign
  url: https://artifacts.apis.io/navistone/skills/navistone-launch-campaign.md
slug: navistone
tags:
- Company
- Marketing
- Direct Mail
- Advertising
- Customer Acquisition
- Audience Targeting
- MarTech
- AdTech
- Postcards
- Retargeting
website: https://www.navistone.com
---
