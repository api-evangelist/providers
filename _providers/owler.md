---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Owler Agentic Access
  operation_count: 6
  slug: owler-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://apiv2.owler.com
  baseurl_source: declared
  description: Provides company premium information
  name: Owler Company Premium API
  slug: owler-company-premium-api-api
- baseURL: https://apiv2.owler.com
  baseurl_source: declared
  description: Provides Competitor Premium information
  name: Owler Competitor Premium API
  slug: owler-competitor-premium-api-api
- baseURL: https://apiv2.owler.com
  baseurl_source: declared
  description: Provides Feed information
  name: Owler Feed API
  slug: owler-feed-api-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/owler/capabilities/owler-capability-edges.yml
  title: Owler Business Capability Map
  type: CapabilityMap
  url: capabilities/owler-capability-edges.yml
- group: other
  title: Meltwater
  type: ParentCompany
  url: https://apis.io/providers/meltwater/
- group: other
  href: https://artifacts.apis.io/owler/overlays/owler-enterprise-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/owler-enterprise-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/owler/agentic-access/owler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/owler-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://corp.owler.com
- group: other
  title: ''
  type: DataLicensing
  url: https://corp.owler.com/data-licensing
- group: build
  title: ''
  type: Integrations
  url: https://corp.owler.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://corp.owler.com/blog
- group: operate
  title: ''
  type: Support
  url: https://owlerinc.happyfox.com/home/
- group: operate
  title: ''
  type: HelpCenter
  url: https://owlerinc.happyfox.com/kb/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.owler.com/checkout/owlerpro
- group: start
  title: ''
  type: Login
  url: https://www.owler.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corp.owler.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.owler.com/privacy-notice
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.owler.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.owler.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.owler.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.owler.com/
- group: design
  href: https://artifacts.apis.io/owler/lifecycle/owler-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/owler-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/owler/plans/owler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/owler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/owler/rate-limits/owler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/owler-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/owler/conventions/owler-conventions.yml
  title: ''
  type: Conventions
  url: conventions/owler-conventions.yml
- group: design
  href: https://artifacts.apis.io/owler/conformance/owler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/owler-conformance.yml
- group: design
  href: https://artifacts.apis.io/owler/errors/owler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/owler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/owler/data-model/owler-data-model.yml
  title: ''
  type: DataModel
  url: data-model/owler-data-model.yml
- group: build
  href: https://artifacts.apis.io/owler/packages/owler-packages.yml
  title: ''
  type: Packages
  url: packages/owler-packages.yml
- group: agent
  href: https://artifacts.apis.io/owler/mcp/owler-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/owler-mcp.yml
- group: agent
  href: https://artifacts.apis.io/owler/llms/owler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owler-llms.txt
- group: agent
  href: https://artifacts.apis.io/owler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/owler/security/owler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owler-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/owler/terms/owler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/owler-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/owler/privacy/owler-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/owler-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/owler/eligibility/owler-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/owler-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/owler/ai-preferences/owler-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/owler-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/owler/data-license/owler-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/owler-data-license.yml
created: '2026-07-17'
description: 'Owler is a crowdsourced competitive- and business-intelligence platform that maintains real-time profiles on more than 20 million public and private companies, tracking firmographics, funding, and news across 45M+ competitive relationships contributed and validated by a community of 5M+ business professionals. It is delivered as web and mobile apps (Owler Community, Pro, and Max), a Chrome extension, and CRM and collaboration integrations (Salesforce, HubSpot, Slack, Microsoft Teams, ChatGPT). The Owler Enterprise API is a real, publicly documented REST API: a Swagger UI developer portal at developers.owler.com renders an OpenAPI 3.0.1 definition (six read operations across Company Premium, Competitor Premium and Feed, served from https://apiv2.owler.com, authenticated with an x-api-key header) that is fetchable at https://developers-v3.owler.com/apis/api3-swagger.json. Access to the data itself is sold through the data-licensing sales motion rather than self-serve signup,
  and Owler ships no first-party SDKs, CLI or MCP server. Owler was acquired by Meltwater in 2021. Added to the API Evangelist network from the Norwest Venture Partners portfolio.'
finops:
- has_sources: true
  method: derived
  name: Owler Finops
  primary_unit: ''
  service_category: ''
  slug: owler-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/owler.png
layout: provider
modified: '2026-08-14'
name: Owler
nav: Providers
network: true
overview: 'Owler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Company Premium API, Competitor Premium API, and Feed API. Tagged areas include Company, Company Intelligence, Sales Intelligence, Competitive Intelligence, and Business Data.


  The Owler catalog on APIs.io includes 1 Spectral governance ruleset.


  Owler''s developer surface includes engineering blog, support, pricing, documentation, API reference, and 30 more developer resources.'
plans:
- name: Owler Plans Pricing
  plan_count: 0
  slug: owler-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Owler Rate Limits
  slug: owler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Owler API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: owler-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 46.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.22
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/owler/owler-2026-08-07T191152.png
security:
- kind: authentication
  name: Owler Authentication
  slug: owler-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Owler Domain Security
  slug: owler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Enrich a company from its domain with Owler
  slug: owler-enrich-company-from-domain
  url: https://artifacts.apis.io/owler/skills/owler-enrich-company-from-domain.md
- name: Map a company's competitive landscape with Owler
  slug: owler-map-competitive-landscape
  url: https://artifacts.apis.io/owler/skills/owler-map-competitive-landscape.md
- name: Monitor company news and funding events with Owler
  slug: owler-monitor-company-news
  url: https://artifacts.apis.io/owler/skills/owler-monitor-company-news.md
slug: owler
tags:
- Company
- Company Intelligence
- Sales Intelligence
- Competitive Intelligence
- Business Data
- Data Licensing
- News Monitoring
- Market Research
- Firmographics
- Company Search
- Funding Data
website: https://corp.owler.com
---
