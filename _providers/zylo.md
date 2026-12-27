---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Zylo Agentic Access
  operation_count: 10
  slug: zylo-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.zylo.com/v1
  baseurl_source: declared
  description: Applications represent SaaS software products tracked within the Zylo platform, including metadata such as owner, category, and custom fields.
  name: Zylo Applications API
  phrasing_intents:
  - id: listApplications
    intent: List tracked SaaS applications
    question: Which SaaS applications are tracked in my Zylo account?
  - id: getApplication
    intent: Get a tracked SaaS application
    question: What category and owner are set on a tracked application?
  - id: updateApplication
    intent: Update a tracked SaaS application
    question: How do I change the owner or category of a tracked application?
  phrasing_ops: 3
  slug: zylo-applications-api
- baseURL: https://api.zylo.com/v1
  baseurl_source: declared
  description: Export Jobs allow you to export subscription data asynchronously. You first create an export job, then retrieve the results when the job is complete.
  name: Zylo Export Jobs API
  phrasing_intents:
  - id: createExportJob
    intent: Start a subscription data export
    question: How do I export my SaaS subscription data to a reporting tool?
  - id: getExportJob
    intent: Get a subscription export job
    question: Has my subscription export finished?
  phrasing_ops: 2
  slug: zylo-export-jobs-api
- baseURL: https://api.zylo.com/v1
  baseurl_source: declared
  description: Import Jobs allow you to import user, license, and activity data from non-integrated applications via CSV upload to optimize license usage across SaaS applications.
  name: Zylo Import Jobs API
  phrasing_intents:
  - id: listImportJobs
    intent: List CSV import jobs for a subscription
    question: Which CSV import jobs have run for a SaaS subscription?
  - id: createImportJob
    intent: Import a CSV of user, license and activity data
    question: How do I upload a CSV of user and license data to a subscription?
  - id: getImportJob
    intent: Get the status of an import job
    question: Has my CSV import job finished and what did it report?
  phrasing_ops: 3
  slug: zylo-import-jobs-api
- baseURL: https://api.zylo.com/v1
  baseurl_source: declared
  description: Subscriptions are configured instances created in the Zylo user interface. They typically have a 1:1 relationship to a given application, though you may also have multiple subscriptions to the same ap
  name: Zylo Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List SaaS subscriptions
    question: Which SaaS subscriptions are configured in my Zylo account?
  - id: getSubscription
    intent: Get a SaaS subscription
    question: What are the details of one SaaS subscription?
  phrasing_ops: 2
  slug: zylo-subscriptions-api
artifact_total: 44
collections:
- collection_type: postman
  name: Zylo Enterprise Applications API
  slug: postman-zylo-applications-api
- collection_type: postman
  name: Zylo Enterprise Applications Export Jobs API
  slug: postman-zylo-export-jobs-api
- collection_type: postman
  name: Zylo Enterprise Applications Import Jobs API
  slug: postman-zylo-import-jobs-api
- collection_type: postman
  name: Zylo Enterprise Applications Subscriptions API
  slug: postman-zylo-subscriptions-api
- collection_type: open
  name: Zylo Enterprise Applications API
  slug: open-zylo-applications-api
- collection_type: open
  name: Zylo Enterprise API
  slug: open-zylo-enterprise
- collection_type: open
  name: Zylo Enterprise Applications Export Jobs API
  slug: open-zylo-export-jobs-api
- collection_type: open
  name: Zylo Enterprise Applications Import Jobs API
  slug: open-zylo-import-jobs-api
- collection_type: open
  name: Zylo Enterprise Applications Subscriptions API
  slug: open-zylo-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/zylo/plans/zylo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zylo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zylo/rate-limits/zylo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zylo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zylo/finops/zylo-finops.yml
  title: ''
  type: FinOps
  url: finops/zylo-finops.yml
- group: other
  href: https://artifacts.apis.io/zylo/capabilities/zylo-capability-edges.yml
  title: Zylo Business Capability Map
  type: CapabilityMap
  url: capabilities/zylo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zylo/overview
- group: agent
  href: https://artifacts.apis.io/zylo/agentic-access/zylo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zylo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zylo/security/zylo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zylo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zylo/security/zylo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zylo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zylo/authentication/zylo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zylo-authentication.yml
- group: company
  title: Zylo | The Leading SaaS Management and Optimization Platform
  type: Website
  url: https://zylo.com/
- group: other
  title: Testimonials and Case Studies - SaaS Management Success Stories | Zylo
  type: Customers
  url: https://zylo.com/customers/
- group: company
  title: Zylo Partners - Smarter SaaS Management Together | Zylo
  type: Partners
  url: https://zylo.com/partners/
- group: operate
  title: Contact Zylo | Get in Touch - How Can We Help? | Zylo
  type: Contact
  url: https://zylo.com/contact/
- group: company
  title: SaaS Management Blog | Zylo
  type: Blog
  url: https://zylo.com/blog/
- group: other
  title: Testimonials and Case Studies - SaaS Management Success Stories | Zylo
  type: CaseStudies
  url: https://zylo.com/customers/
- group: other
  title: SaaS Management Events | Zylo
  type: Events
  url: https://zylo.com/events/
- group: other
  title: 'SaaSMe Unfiltered: The SaaS Management Podcast | Zylo'
  type: Podcast
  url: https://podcast.zylo.com/public/112/SaaSMe-Unfiltered%3A-The-SaaS-Management-Podcast-c316deea
- group: learn
  title: SaaS Management Videos | Zylo
  type: Videos
  url: https://zylo.com/videos/
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/zyloapp/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/zylo
- group: learn
  title: SaaS Management Webinars | Zylo
  type: Webinars
  url: https://zylo.com/webinars/
- group: start
  title: Zylo | Login
  type: Login
  url: https://app.zylo.com/login
- group: commercial
  title: Privacy Policy | Zylo
  type: PrivacyPolicy
  url: https://zylo.com/privacy-policy/
- group: commercial
  title: MSA | Zylo
  type: TermsOfService
  url: https://zylo.com/msa/
- group: commercial
  title: Zylo SaaS Management Pricing Overview
  type: Pricing
  url: https://zylo.com/pricing/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.zylo.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/zylo/terms/zylo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zylo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zylo/privacy/zylo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zylo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zylo/eligibility/zylo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zylo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zylo/data-license/zylo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zylo-data-license.yml
created: '2025-07-15'
description: Zylo is a SaaS management platform that helps organizations optimize their software usage and spending. By providing insights into software utilization, licensing agreements, and renewal dates, Zylo enables companies to make informed decisions about their software investments. With Zylo, businesses can track their software expenses, manage subscriptions, and ensure compliance with licensing agreements.
features:
- name: SaaS Management
- name: SaaS Spend
- name: Application Spend
- name: Application Utilization
- name: Renewal Data
- name: SaaS Inventory Management
- name: License Mangement
- name: Renewal Management
- name: Pricing Benchmarks
- name: Application Benchmarks
- name: Visiblity
- name: Cost Optimization
- name: SaaS Discovery
- name: SaaS Governance
- name: Software License Management
- name: SaaS Optimization
- name: Employee Productivity
finops:
- has_sources: true
  method: derived
  name: Zylo Finops
  primary_unit: ''
  service_category: ''
  slug: zylo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zylo.png
json_schemas:
- name: Zylo Application
  property_count: 11
  slug: application
- name: Zylo Export Job
  property_count: 6
  slug: export-job
- name: Zylo Import Job
  property_count: 9
  slug: import-job
- name: Zylo Subscription
  property_count: 13
  slug: subscription
jsonld:
- class_count: 2
  name: Zylo Context
  property_count: 4
  slug: zylo-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.zylo.com over HTTP; 6 tools listed.
  name: Zylo MCP Server
  slug: zylo
modified: '2026-05-19'
name: Zylo
nav: Providers
network: true
overview: 'Zylo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Applications API, Export Jobs API, Import Jobs API, and 1 more. Tagged areas include Budgets, SaaS Management, and Spend.


  The Zylo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zylo''s developer surface includes authentication, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Zylo Plans Pricing
  plan_count: 3
  slug: zylo-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Zylo Rate Limits
  slug: zylo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zylo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zylo-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.4
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.3
    catalog_earned_first_party: 12.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 9.8
    contract_quality: 68.4
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zylo/zylo-2026-06-20T202009.png
security:
- kind: authentication
  name: Zylo Authentication
  slug: zylo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zylo Domain Security
  slug: zylo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zylo Trust Center
  slug: zylo-trust-center
  summary_line: SOC 2, GDPR
slug: zylo
tags:
- Budgets
- SaaS Management
- Spend
website: https://zylo.com/
---
