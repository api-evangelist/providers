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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FDC3 Agentic Access
  operation_count: 5
  slug: fdc3-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 5
apis:
- description: The FDC3 Desktop Agent API is the primary interface for application interoperability on the financial desktop. It provides a JavaScript/TypeScript API that applications use to open other applications,
  name: FDC3 Desktop Agent API
  slug: desktop-agent-api
- description: The FDC3 App Directory (AppD) is a REST API standard for registering and discovering financial desktop applications. Desktop Agents query App Directories to resolve application definitions when launch
  name: FDC3 App Directory API
  slug: app-directory-api
- description: FDC3 Context Data defines a standard set of typed data structures used to carry information between financial applications when broadcasting or raising intents. Context types include instruments, posi
  name: FDC3 Context Data
  slug: context-data
- description: FDC3 Intents are standardized verbs that applications use to request functionality from other applications on the financial desktop. Standard intents include ViewChart, ViewQuote, ViewNews, ViewAnalys
  name: FDC3 Intents
  slug: intents
- description: 'FDC3 Desktop Agent Bridging (DAB) is a wire protocol that enables multiple Desktop Agent implementations to interoperate, allowing applications running under different Desktop Agents to share context '
  name: FDC3 Desktop Agent Bridging
  slug: desktop-agent-bridging
- baseURL: /appd
  baseurl_source: spec
  description: The Application API from FDC3 — 5 operation(s) for application.
  name: FDC3 Application API
  slug: fdc3-application-api
artifact_total: 17
collections:
- collection_type: open
  name: FDC3 Directory Application API
  slug: open-fdc3-application-api
common:
- group: commercial
  href: https://artifacts.apis.io/fdc3/plans/fdc3-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fdc3-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fdc3/rate-limits/fdc3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fdc3-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fdc3/finops/fdc3-finops.yml
  title: ''
  type: FinOps
  url: finops/fdc3-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/finos/FDC3/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/finos/FDC3/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/finos/FDC3/blob/main/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/fdc3/agentic-access/fdc3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fdc3-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fdc3/security/fdc3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fdc3-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fdc3/authentication/fdc3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fdc3-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fdc3.finos.org
- group: docs
  title: ''
  type: Documentation
  url: https://fdc3.finos.org/docs/fdc3-intro
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/finos
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/finos/FDC3
- group: operate
  title: ''
  type: Slack
  url: https://finos-lf.slack.com/messages/fdc3
- group: other
  title: ''
  type: MailingList
  url: mailto:fdc3+subscribe@finos.org
- group: operate
  title: ''
  type: Community
  url: https://www.finos.org/community
- group: company
  title: ''
  type: Blog
  url: https://www.finos.org/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/finos/FDC3/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/finos/FDC3/blob/main/LICENSE.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/finos/FDC3/blob/main/LICENSE.md
- group: other
  title: ''
  type: Contributing
  url: https://github.com/finos/FDC3/blob/main/CONTRIBUTING.md
- group: operate
  title: ''
  type: Status
  url: https://github.com/finos/FDC3/releases
- group: commercial
  href: https://artifacts.apis.io/fdc3/terms/fdc3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fdc3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fdc3/eligibility/fdc3-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fdc3-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fdc3/data-license/fdc3-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fdc3-data-license.yml
created: '2026-06-13'
description: FDC3 (Financial Desktop Connectivity and Collaboration Consortium) is an open standard hosted by FINOS for interoperability between financial desktop applications. The standard defines how applications launch other apps, share typed context data, raise and resolve intents across the financial desktop, and register themselves in an App Directory. FDC3 eliminates the need for custom bilateral agreements between software vendors and enables plug-and-play integration workflows for financial services firms. Current version is 2.2, licensed under the Community Specification License 1.0 with code released under Apache 2.0.
examples:
- key_count: 17
  name: FDC3 Workbench App
  slug: fdc3-workbench-app
finops:
- has_sources: true
  method: generated
  name: FDC3 Finops
  primary_unit: ''
  service_category: Open Standard / Specification
  slug: fdc3-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fdc3.png
json_schemas:
- name: Appd.Schema
  property_count: 0
  slug: appd.schema
jsonld:
- class_count: 28
  name: Fdc3 Context
  property_count: 19
  slug: fdc3-context
layout: provider
modified: '2026-06-13'
name: FDC3
nav: Providers
network: true
overview: 'FDC3 publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including App Directory API, Application API, and 4 more. Tagged areas include Financial Services, Fintech, Desktop Interoperability, Open Standard, and FINOS.


  The FDC3 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FDC3''s developer surface includes authentication, documentation, engineering blog, changelog, status page, and 20 more developer resources.'
plans:
- name: FDC3 Plans Pricing
  plan_count: 5
  slug: fdc3-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: FDC3 Rate Limits
  slug: fdc3-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FDC3 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fdc3-jsonschema-spectral-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.7
    catalog_earned_first_party: 0.0
    catalog_gap: 54.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 59.9
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fdc3/fdc3-2026-06-20T181104.png
security:
- kind: authentication
  name: FDC3 Authentication
  slug: fdc3-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FDC3 Domain Security
  slug: fdc3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fdc3
tags:
- Financial Services
- Fintech
- Desktop Interoperability
- Open Standard
- FINOS
- Context Sharing
- Intents
website: https://fdc3.finos.org
---
