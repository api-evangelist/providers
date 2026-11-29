---
access_model:
  confidence: high
  label: Usage-Based
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.clerk.io/pricing
  - https://www.clerk.io/free-trial
  - plans/clerk-io-plans-pricing.yml
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: Clerk.js is the browser-side JavaScript library for embedding Clerk.io recommendation slots, search, and email opens on a storefront, with Liquid templating support and event tracking.
  name: Clerk.js Client Library
  slug: clerkjs
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Accessories API from Clerk.io — 1 operation(s) for accessories.
  name: Clerk.io Accessories API
  slug: clerk-io-accessories-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Audiences API from Clerk.io — 3 operation(s) for audiences.
  name: Clerk.io Audiences API
  slug: clerk-io-audiences-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Campaigns API from Clerk.io — 2 operation(s) for campaigns.
  name: Clerk.io Campaigns API
  slug: clerk-io-campaigns-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Merchandising API from Clerk.io — 4 operation(s) for merchandising.
  name: Clerk.io Merchandising API
  slug: clerk-io-merchandising-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Privacy API from Clerk.io — 2 operation(s) for privacy.
  name: Clerk.io Privacy API
  slug: clerk-io-privacy-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Recommendations API from Clerk.io — 25 operation(s) for recommendations.
  name: Clerk.io Recommendations API
  slug: clerk-io-recommendations-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Search API from Clerk.io — 6 operation(s) for search.
  name: Clerk.io Search API
  slug: clerk-io-search-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Categories API from Clerk.io — 1 operation(s) for categories.
  name: Clerk.io Categories API
  slug: clerk-io-categories-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Customers API from Clerk.io — 1 operation(s) for customers.
  name: Clerk.io Customers API
  slug: clerk-io-customers-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Customized Search API from Clerk.io — 1 operation(s) for customized search.
  name: Clerk.io Customized Search API
  slug: clerk-io-customized-search-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Log API from Clerk.io — 9 operation(s) for log.
  name: Clerk.io Log API
  slug: clerk-io-log-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Orders API from Clerk.io — 2 operation(s) for orders.
  name: Clerk.io Orders API
  slug: clerk-io-orders-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Pages API from Clerk.io — 1 operation(s) for pages.
  name: Clerk.io Pages API
  slug: clerk-io-pages-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Product API from Clerk.io — 4 operation(s) for product.
  name: Clerk.io Product API
  slug: clerk-io-product-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Products API from Clerk.io — 1 operation(s) for products.
  name: Clerk.io Products API
  slug: clerk-io-products-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Redirects API from Clerk.io — 1 operation(s) for redirects.
  name: Clerk.io Redirects API
  slug: clerk-io-redirects-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Subscriber API from Clerk.io — 2 operation(s) for subscriber.
  name: Clerk.io Subscriber API
  slug: clerk-io-subscriber-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Synonyms API from Clerk.io — 1 operation(s) for synonyms.
  name: Clerk.io Synonyms API
  slug: clerk-io-synonyms-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Token API from Clerk.io — 1 operation(s) for token.
  name: Clerk.io Token API
  slug: clerk-io-token-api
artifact_total: 36
collections:
- collection_type: open
  name: Clerk.io API
  slug: open-clerk-io
common:
- group: other
  href: https://artifacts.apis.io/clerk-io/capabilities/clerk-io-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/clerk-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/clerk-io/authentication/clerk-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clerk-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clerk-io/security/clerk-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clerk-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clerk-io/security/clerk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerk-io-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clerkio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clerk-io
- group: company
  title: ''
  type: Website
  url: https://www.clerk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clerk.io/
- group: other
  title: ''
  type: Knowledgebase
  url: https://help.clerk.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clerk.io/
- group: company
  title: ''
  type: Blog
  url: https://www.clerk.io/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clerk.io/pricing
- group: company
  title: ''
  type: Partners
  url: https://www.clerk.io/partners
- group: auth
  title: ''
  type: Trust Center
  url: https://trust.clerk.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clerk.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clerk.io/privacy
- group: design
  href: https://artifacts.apis.io/clerk-io/json-ld/clerk-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clerk-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clerk-io/rules/clerk-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clerk-io-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.clerk.io/llms.txt
- group: agent
  href: https://artifacts.apis.io/clerk-io/llms/clerk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clerk-io-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.clerk.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clerk.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clerk.io/docs/how-the-clerkio-platform-works
- group: operate
  title: ''
  type: Support
  url: https://help.clerk.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.clerk.io/free-trial
- group: start
  title: ''
  type: Login
  url: https://my.clerk.io/
- group: build
  href: https://artifacts.apis.io/clerk-io/packages/clerk-io-packages.yml
  title: ''
  type: Packages
  url: packages/clerk-io-packages.yml
- group: build
  href: https://artifacts.apis.io/clerk-io/packages/clerk-io-packages.yml
  title: ''
  type: SDKs
  url: packages/clerk-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/clerk-io/mcp/clerk-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clerk-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/clerk-io/mcp/clerk-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clerk-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/overlays/clerk-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clerk-io-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/clerk-io/conformance/clerk-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clerk-io-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clerk.io/
- group: design
  href: https://artifacts.apis.io/clerk-io/errors/clerk-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clerk-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/lifecycle/clerk-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clerk-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/conventions/clerk-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clerk-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/data-model/clerk-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clerk-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/components/clerk-io-components.yml
  title: ''
  type: Components
  url: components/clerk-io-components.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/plans/clerk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clerk-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clerk-io/rate-limits/clerk-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clerk-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/finops/clerk-io-finops.yml
  title: ''
  type: FinOps
  url: finops/clerk-io-finops.yml
- group: agent
  href: https://artifacts.apis.io/clerk-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/terms/clerk-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clerk-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/privacy/clerk-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clerk-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/compliance/clerk-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clerk-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/eligibility/clerk-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clerk-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/data-license/clerk-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clerk-io-data-license.yml
created: '2025-02-08'
description: Clerk.io is an e-commerce personalization platform that uses artificial intelligence and machine learning to deliver tailored product recommendations, on-site search results, audience-segmented email campaigns, and merchandising controls for online retailers. The platform exposes a REST API for product, category, order, and customer data ingestion, plus client-side JavaScript and Liquid templating for recommendation slots and search experiences.
finops:
- has_sources: true
  method: derived
  name: Clerk.io Finops
  primary_unit: hour
  service_category: ''
  slug: clerk-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clerk-io.png
jsonld:
- class_count: 0
  name: Clerk Io Context
  property_count: 5
  slug: clerk-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.clerk.io over HTTP.
  name: Clerk.io MCP Server
  slug: clerk-io-docs
modified: '2026-08-13'
name: Clerk.io
nav: Providers
network: true
overview: 'Clerk.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accessories API, Audiences API, Campaigns API, and 17 more. Tagged areas include Artificial Intelligence, Commerce, E-Commerce, Email Marketing, and Personalization.


  The Clerk.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clerk.io''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, support, and 40 more developer resources.'
plans:
- name: Clerk.io Plans Pricing
  plan_count: 6
  slug: clerk-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Clerk.io Rate Limits
  slug: clerk-io-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Clerk.io API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: clerk-io-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.11
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 15.9
    contract_quality: 61.0
    developer_ergonomics: 47.0
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 56.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clerk-io/clerk-io-2026-06-20T174507.png
security:
- kind: authentication
  name: Clerk.io Authentication
  slug: clerk-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Clerk.io Domain Security
  slug: clerk-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clerk.io Trust Center
  slug: clerk-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 6
skills:
- name: clerk-io-catalog-sync
  slug: clerk-io-catalog-sync
- name: clerk-io-merchandising
  slug: clerk-io-merchandising
- name: clerk-io-order-and-behaviour-ingest
  slug: clerk-io-order-and-behaviour-ingest
- name: clerk-io-privacy-requests
  slug: clerk-io-privacy-requests
- name: clerk-io-recommendations
  slug: clerk-io-recommendations
- name: clerk-io-search
  slug: clerk-io-search
slug: clerk-io
tags:
- Artificial Intelligence
- Commerce
- E-Commerce
- Email Marketing
- Personalization
- Recommendations
- Search
website: https://www.clerk.io/
---
