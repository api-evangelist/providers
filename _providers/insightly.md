---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Insightly Agentic Access
  operation_count: 12
  slug: insightly-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- description: REST API for managing contacts, organizations, leads, opportunities, projects, tasks, events, products, price books, quotes, and custom objects in Insightly. Uses HTTP Basic authentication with a Base
  name: Insightly REST API v3.1
  slug: rest-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Contacts API from Insightly — 3 operation(s) for contacts.
  name: Insightly Contacts API
  slug: insightly-contacts-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Leads API from Insightly — 1 operation(s) for leads.
  name: Insightly Leads API
  slug: insightly-leads-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Opportunities API from Insightly — 1 operation(s) for opportunities.
  name: Insightly Opportunities API
  slug: insightly-opportunities-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Organisations API from Insightly — 1 operation(s) for organisations.
  name: Insightly Organisations API
  slug: insightly-organisations-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Products API from Insightly — 1 operation(s) for products.
  name: Insightly Products API
  slug: insightly-products-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Projects API from Insightly — 1 operation(s) for projects.
  name: Insightly Projects API
  slug: insightly-projects-api
- baseURL: https://api.{pod}.insightly.com/v3.1
  baseurl_source: declared
  description: The Quotations API from Insightly — 1 operation(s) for quotations.
  name: Insightly Quotations API
  slug: insightly-quotations-api
artifact_total: 21
collections:
- collection_type: open
  name: Insightly CRM Contacts API
  slug: open-insightly-contacts-api
- collection_type: open
  name: Insightly CRM Contacts Leads API
  slug: open-insightly-leads-api
- collection_type: open
  name: Insightly CRM Contacts Opportunities API
  slug: open-insightly-opportunities-api
- collection_type: open
  name: Insightly CRM Contacts Organisations API
  slug: open-insightly-organisations-api
- collection_type: open
  name: Insightly CRM Contacts Products API
  slug: open-insightly-products-api
- collection_type: open
  name: Insightly CRM Contacts Projects API
  slug: open-insightly-projects-api
- collection_type: open
  name: Insightly CRM Contacts Quotations API
  slug: open-insightly-quotations-api
- collection_type: open
  name: Insightly CRM API
  slug: open-insightly
common:
- group: other
  href: https://artifacts.apis.io/insightly/capabilities/insightly-capability-edges.yml
  title: Insightly Business Capability Map
  type: CapabilityMap
  url: capabilities/insightly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/insightly/agentic-access/insightly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insightly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/insightly/security/insightly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insightly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insightly/security/insightly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insightly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/insightly/authentication/insightly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insightly-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Insightly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/insightly
- group: company
  title: ''
  type: Website
  url: https://www.insightly.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.insightly.com/v3.1/Help
- group: operate
  title: ''
  type: Support
  url: https://support.insightly.com
- group: start
  title: ''
  type: Signup
  url: https://www.insightly.com/signup/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.insightly.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.insightly.com/blog
created: '2026-05-11'
description: Insightly is a CRM and project management platform for small and mid-sized businesses, combining contact and lead management, opportunity pipelines, project delivery, and marketing automation. The Insightly REST API provides programmatic access to contacts, organizations, leads, opportunities, projects, products, price books, quotes, and custom objects for CRM integrations and workflow automation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insightly.png
layout: provider
modified: '2026-05-11'
name: Insightly
nav: Providers
network: true
overview: 'Insightly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Contacts API, Leads API, Opportunities API, and 5 more. Tagged areas include CRM, Project Management, Lead Management, Opportunities, and Contacts.


  The Insightly catalog on APIs.io includes 1 Spectral governance ruleset.


  Insightly''s developer surface includes authentication, documentation, support, signup flow, pricing, engineering blog, and 7 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Insightly API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: insightly-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 33.1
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
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/insightly/insightly-2026-06-20T183401.png
security:
- kind: authentication
  name: Insightly Authentication
  slug: insightly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Insightly Domain Security
  slug: insightly-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Insightly Vulnerability Disclosure
  slug: insightly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: insightly
tags:
- CRM
- Project Management
- Lead Management
- Opportunities
- Contacts
- Small Business
website: https://www.insightly.com
---
