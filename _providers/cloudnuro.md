---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Unified SaaS and Cloud FinOps platform offering app discovery, subscription management, user lifecycle automation, contract and renewal tracking, license optimization, chargeback, and policy-based gov
  name: CloudNuro SaaS Management Platform
  slug: cloudnuro-platform
- description: Dedicated management module for Microsoft 365 environments including license, group, and policy oversight.
  name: CloudNuro Microsoft 365 Custodian
  slug: cloudnuro-microsoft365-custodian
- description: Salesforce-specific governance, license optimization, and access control.
  name: CloudNuro Salesforce Custodian
  slug: cloudnuro-salesforce-custodian
- description: ServiceNow application management and license oversight.
  name: CloudNuro ServiceNow Custodian
  slug: cloudnuro-servicenow-custodian
- description: Cross-platform SaaS, PaaS, and IaaS management for AWS, Azure, GCP, and OCI under a single FinOps view.
  name: CloudNuro Unified Cloud Custodian
  slug: cloudnuro-unified-cloud-custodian
- description: AI workload oversight, governance, and cost allocation for enterprise AI usage.
  name: CloudNuro AI Custodian
  slug: cloudnuro-ai-custodian
- description: Financial accountability and SaaS/cloud cost allocation across departments and cost centers.
  name: CloudNuro Chargeback
  slug: cloudnuro-chargeback
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/cloudnuro/finops/cloudnuro-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudnuro-finops.yml
- group: operate
  href: https://artifacts.apis.io/cloudnuro/rate-limits/cloudnuro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudnuro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudnuro/plans/cloudnuro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudnuro-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cloudnuro.ai/security
- group: agent
  href: https://artifacts.apis.io/cloudnuro/llms/cloudnuro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudnuro-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudnuro/hosts/cloudnuro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudnuro-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudnuro/integrations/cloudnuro-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudnuro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudnuro/vendors/cloudnuro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudnuro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudnuro.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.cloudnuro.ai/signup
- group: auth
  title: ''
  type: Security
  url: https://www.cloudnuro.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudnuro.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudnuro.ai/pricing-page
- group: company
  title: ''
  type: Newsroom
  url: https://www.cloudnuro.ai/newsroom/cloudnuro-wins-chicago-innovation-award
- group: auth
  href: https://artifacts.apis.io/cloudnuro/security/cloudnuro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudnuro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudnuro/security/cloudnuro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudnuro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudnuro.ai
- group: other
  title: ''
  type: Product Overview
  url: https://www.cloudnuro.ai/product-overview
- group: build
  title: ''
  type: Integrations
  url: https://www.cloudnuro.ai/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.cloudnuro.ai/blog
- group: other
  title: ''
  type: Solutions
  url: https://www.cloudnuro.ai/solutions/it-operations
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.microsoft.com/en-us/product/web-apps/cloudnurocorp1684298468280.cloudnuro
- group: operate
  title: ''
  type: Contact
  url: https://www.cloudnuro.ai/contact-us
- group: design
  href: https://artifacts.apis.io/cloudnuro/json-ld/cloudnuro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudnuro-context.jsonld
- group: other
  href: https://artifacts.apis.io/cloudnuro/compliance/cloudnuro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudnuro-compliance.yml
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.cloudnuro.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: CloudNuro is an enterprise SaaS management and FinOps platform that combines SaaS discovery (shadow IT), SaaS subscription and license optimization, user lifecycle and compliance management, SaaS-Chargeback and cost allocation, and Cloud FinOps for AWS, Azure, GCP, and OCI. It offers 400+ pre-built connectors to leading SaaS, IaaS, IAM, ITSM, HR, and security platforms. CloudNuro is SOC 2 Type II certified and has been recognized by Gartner in the SaaS Management Platforms market guide.
finops:
- has_sources: false
  method: generated
  name: CloudNuro Finops
  primary_unit: request
  service_category: API
  slug: cloudnuro-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudnuro.png
jsonld:
- class_count: 0
  name: Cloudnuro Context
  property_count: 5
  slug: cloudnuro-context
layout: provider
modified: '2026-04-26'
name: CloudNuro
nav: Providers
network: true
overview: 'CloudNuro is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud FinOps, Compliance, Cost Optimization, License Management, and SaaS Management.


  The CloudNuro catalog on APIs.io includes 1 JSON-LD context.


  CloudNuro''s developer surface includes signup flow, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: CloudNuro Plans Pricing
  plan_count: 1
  slug: cloudnuro-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: CloudNuro Rate Limits
  slug: cloudnuro-rate-limits
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 27.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.0
    catalog_earned_first_party: 8.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 16.7
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudnuro/cloudnuro-2026-06-20T174615.png
security:
- kind: domain-security
  name: CloudNuro Domain Security
  slug: cloudnuro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CloudNuro Trust Center
  slug: cloudnuro-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: cloudnuro
tags:
- Cloud FinOps
- Compliance
- Cost Optimization
- License Management
- SaaS Management
- Shadow IT
- SSPM
website: https://www.cloudnuro.ai
---
