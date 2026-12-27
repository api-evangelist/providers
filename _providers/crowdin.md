---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Crowdin Agentic Access
  operation_count: 23
  slug: crowdin-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- description: Full-coverage REST API for Crowdin and Crowdin Enterprise. Resources include projects, files, source strings, string translations, string comments, screenshots, glossaries, MT engines, TMs, tasks, wor
  name: Crowdin REST API v2
  slug: api-v2
- description: Single-endpoint GraphQL API for Crowdin Enterprise. Authentication via Bearer token using a Personal Access Token or OAuth 2 access token.
  name: Crowdin GraphQL API
  slug: graphql
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The Files API from Crowdin — 2 operation(s) for files.
  name: Crowdin Files API
  slug: crowdin-files-api
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The Glossaries API from Crowdin — 2 operation(s) for glossaries.
  name: Crowdin Glossaries API
  slug: crowdin-glossaries-api
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The Projects API from Crowdin — 2 operation(s) for projects.
  name: Crowdin Projects API
  slug: crowdin-projects-api
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The Screenshots API from Crowdin — 1 operation(s) for screenshots.
  name: Crowdin Screenshots API
  slug: crowdin-screenshots-api
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The SourceStrings API from Crowdin — 2 operation(s) for sourcestrings.
  name: Crowdin SourceStrings API
  slug: crowdin-sourcestrings-api
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The StringTranslations API from Crowdin — 1 operation(s) for stringtranslations.
  name: Crowdin StringTranslations API
  slug: crowdin-stringtranslations-api
- baseURL: https://api.crowdin.com/api/v2
  baseurl_source: declared
  description: The Webhooks API from Crowdin — 1 operation(s) for webhooks.
  name: Crowdin Webhooks API
  slug: crowdin-webhooks-api
artifact_total: 27
collections:
- collection_type: open
  name: Crowdin REST API v2 Files API
  slug: open-crowdin-files-api
- collection_type: open
  name: Crowdin REST API v2 Files Glossaries API
  slug: open-crowdin-glossaries-api
- collection_type: open
  name: Crowdin REST API v2 Files Projects API
  slug: open-crowdin-projects-api
- collection_type: open
  name: Crowdin REST API v2 Files Screenshots API
  slug: open-crowdin-screenshots-api
- collection_type: open
  name: Crowdin REST API v2 Files SourceStrings API
  slug: open-crowdin-sourcestrings-api
- collection_type: open
  name: Crowdin REST API v2 Files StringTranslations API
  slug: open-crowdin-stringtranslations-api
- collection_type: open
  name: Crowdin REST API v2 Files Webhooks API
  slug: open-crowdin-webhooks-api
- collection_type: open
  name: Crowdin REST API v2
  slug: open-crowdin
common:
- group: agent
  href: https://artifacts.apis.io/crowdin/agentic-access/crowdin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crowdin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crowdin/security/crowdin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crowdin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crowdin/security/crowdin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crowdin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crowdin/security/crowdin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crowdin/authentication/crowdin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crowdin-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://crowdin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.crowdin.com/developer/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/crowdin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crowdin
- group: commercial
  href: https://artifacts.apis.io/crowdin/plans/crowdin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crowdin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crowdin/rate-limits/crowdin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crowdin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crowdin/finops/crowdin-finops.yml
  title: ''
  type: FinOps
  url: finops/crowdin-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.crowdin.com/feed.xml
- group: other
  href: https://artifacts.apis.io/crowdin/compliance/crowdin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crowdin-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crowdin/skills
created: '2026-05-23'
description: Crowdin is a localization management platform for software, mobile, games, and documentation. It offers a REST API v2 covering projects, files, strings, translations, screenshots, glossaries, MT engines, and webhooks, plus a single GraphQL endpoint. Authentication uses Personal Access Tokens or OAuth 2. Official client libraries are published for JavaScript/TypeScript, Python, PHP, .NET, Java, and Ruby. Crowdin Enterprise customers get a per-tenant domain (e.g. https://{domain}.api.crowdin.com).
finops:
- has_sources: false
  method: generated
  name: Crowdin Finops
  primary_unit: ''
  service_category: API
  slug: crowdin-finops
  template: true
graphqls:
- description: Single-endpoint GraphQL API for Crowdin Enterprise. Authentication via Bearer token using a Personal Access Token or OAuth 2 access token.
  name: Crowdin GraphQL API
  slug: crowdin-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crowdin.png
layout: provider
modified: '2026-05-23'
name: Crowdin
nav: Providers
network: true
overview: 'Crowdin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Files API, Glossaries API, Projects API, and 6 more. Tagged areas include Localization, Translation, TMS, REST, and GraphQL.


  The Crowdin catalog on APIs.io includes 1 Spectral governance ruleset.


  Crowdin''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Crowdin Plans Pricing
  plan_count: 1
  slug: crowdin-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Crowdin Rate Limits
  slug: crowdin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Crowdin API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: crowdin-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 55.1
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crowdin/crowdin-2026-06-20T175254.png
security:
- kind: authentication
  name: Crowdin Authentication
  slug: crowdin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Crowdin Domain Security
  slug: crowdin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crowdin Vulnerability Disclosure
  slug: crowdin-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Crowdin Trust Center
  slug: crowdin-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: crowdin
tags:
- Localization
- Translation
- TMS
- REST
- GraphQL
- Developer Tools
- Enterprise
website: https://crowdin.com/
---
