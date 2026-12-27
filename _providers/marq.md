---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Marq Agentic Access
  operation_count: 48
  slug: marq-agentic-access
  summary_line: 48 operations · 23 acting · 1 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Approvals API from Marq, for approvals.
  name: Marq Approvals API
  slug: marq-approvals-api
- baseURL: https://data.app.marq.com/
  baseurl_source: declared
  description: The DataSetGrants API from Marq, for datasetgrants.
  name: Marq Data Set Grants API
  slug: marq-datasetgrants-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The ExportJobs API from Marq, for exportjobs.
  name: Marq Export Jobs API
  slug: marq-exportjobs-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Folders API from Marq, for folders.
  name: Marq Folders API
  slug: marq-folders-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Print API from Marq, for print.
  name: Marq Print API
  slug: marq-print-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Projects API from Marq, for projects.
  name: Marq Projects API
  slug: marq-projects-api
- baseURL: https://data.app.marq.com/
  baseurl_source: declared
  description: The SourceGrants API from Marq, for sourcegrants.
  name: Marq Source Grants API
  slug: marq-sourcegrants-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Template Categories API from Marq, for template categories.
  name: Marq Template Categories API
  slug: marq-template-categories-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Templates API from Marq, for templates.
  name: Marq Templates API
  slug: marq-templates-api
- baseURL: https://users.app.marq.com/oauth2
  baseurl_source: declared
  description: The Token API from Marq, for token.
  name: Marq Token API
  slug: marq-token-api
- baseURL: https://users.app.marq.com/scim/v2/press
  baseurl_source: declared
  description: The Users API from Marq, for users.
  name: Marq Users API
  slug: marq-users-api
- baseURL: https://api.marq.com/
  baseurl_source: declared
  description: The Webhooks API from Marq, for webhooks.
  name: Marq Webhooks API
  slug: marq-webhooks-api
- baseURL: https://data.app.marq.com/
  baseurl_source: declared
  description: The Data Sources API from Marq, for data sources.
  name: Marq Data Sources API
  slug: marq-data-sources-api
artifact_total: 21
asyncapis:
- description: ''
  name: Marq Webhooks
  slug: marq-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/marq/agentic-access/marq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marq-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/marq/rate-limits/marq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marq/plans/marq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marq/rules/marq-rules.yml
  title: ''
  type: Spectral
  url: rules/marq-rules.yml
- group: design
  href: https://artifacts.apis.io/marq/asyncapi/marq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/marq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/marq/conventions/marq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marq-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marq/authentication/marq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marq-authentication.yml
- group: design
  href: https://artifacts.apis.io/marq/errors/marq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marq/conformance/marq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marq/llms/marq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marq-llms.txt
- group: other
  href: https://artifacts.apis.io/marq/hosts/marq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marq-hosts.yml
- group: other
  href: https://artifacts.apis.io/marq/vendors/marq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marq.com/pages/tos/
- group: operate
  title: ''
  type: Support
  url: https://help.marq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marq.com/pages/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marq.com/pages/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.marq.com/pages/press/
- group: company
  title: ''
  type: Blog
  url: https://www.marq.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.marq.com/reference
- group: start
  title: ''
  type: SignUp
  url: https://app.marq.com/users/registerLevel#/brandOnboarding
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.marq.com/reference/getting-started-with-your-api-1
- group: docs
  title: ''
  type: Documentation
  url: https://developers.marq.com/
- group: auth
  href: https://artifacts.apis.io/marq/security/marq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marq.com
created: '2026-12-15'
description: Marq (formerly Lucidpress) provides a brand enablement platform that helps teams create, manage, and distribute on‑brand content at scale. The SaaS solution offers template libraries, AI‑assisted design, brand guidelines enforcement, and integrations with CRM and DAM systems, enabling consistent brand experiences across print and digital channels.
image: https://www.marq.com/wp-content/uploads/2026/01/Marq_Website_Feature-01.webp
layout: provider
modified: '2026-12-15'
name: Marq
nav: Providers
network: true
overview: 'Marq publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Approvals API, Data Set Grants API, Export Jobs API, and 10 more. Tagged areas include Company, Brands, Software-as-a-Service, Design, and Marketing.


  The Marq catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Marq''s developer surface includes authentication, support, pricing, engineering blog, API reference, signup flow, getting-started guide, and 17 more developer resources.'
plans:
- name: Marq Plans Pricing
  plan_count: 4
  slug: marq-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Marq Rate Limits
  slug: marq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Marq API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 7
  slug: marq-rules
scopes:
- name: Marq Scopes
  scope_count: 0
  slug: marq-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.6
    developer_ergonomics: 46.5
    discoverability: 80.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Marq Authentication
  slug: marq-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Marq Domain Security
  slug: marq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marq
tags:
- Company
- Brands
- Software-as-a-Service
- Design
- Marketing
website: https://www.marq.com
---
