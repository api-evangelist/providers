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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.smartersorting.com
  baseurl_source: declared
  description: The Api(.*) API from Smarter Sorting — 1 operation(s) for api(.*).
  name: Smarter Sorting Api(.*) API
  slug: smarter-sorting-api-api
- baseURL: https://api.smartersorting.com
  baseurl_source: declared
  description: The Assets(.*) API from Smarter Sorting — 1 operation(s) for assets(.*).
  name: Smarter Sorting Assets(.*) API
  slug: smarter-sorting-assets-api
- baseURL: https://api.smartersorting.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Docs(.*) API from Smarter Sorting — 2 operation(s) for docs(.*).
  name: Smarter Sorting Docs(.*) API
  slug: smarter-sorting-docs-api
- baseURL: https://api.smartersorting.com
  baseurl_source: declared
  description: The products API from Smarter Sorting — 4 operation(s) for products.
  name: Smarter Sorting Products API
  slug: smarter-sorting-products-api
artifact_total: 15
asyncapis:
- description: ''
  name: Smarter Sorting Event Surface
  slug: smarter-sorting-event-surface
common:
- group: operate
  href: https://artifacts.apis.io/smarter-sorting/rate-limits/smarter-sorting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smarter-sorting-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/smarter-sorting/capabilities/smarter-sorting-capability-edges.yml
  title: Smarter Sorting Business Capability Map
  type: CapabilityMap
  url: capabilities/smarter-sorting-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/smarter-sorting/overlays/smarter-sorting-customer-classification-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smarter-sorting-customer-classification-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smarter-sorting/mcp/smarter-sorting-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smarter-sorting-mcp.yml
- group: auth
  href: https://artifacts.apis.io/smarter-sorting/security/smarter-sorting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarter-sorting-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smarter-sorting/authentication/smarter-sorting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarter-sorting-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartersorting.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.smartersorting.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.smartersorting.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.smartersorting.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://api.smartersorting.com/docs#setup
- group: operate
  title: ''
  type: Support
  url: https://support.smartersorting.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.smartersorting.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smartersorting.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartersorting.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartersorting.com/legal/privacy-policy
- group: design
  href: https://artifacts.apis.io/smarter-sorting/conformance/smarter-sorting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarter-sorting-conformance.yml
- group: auth
  href: https://artifacts.apis.io/smarter-sorting/security/smarter-sorting-trust-center.yml
  title: ''
  type: Compliance
  url: security/smarter-sorting-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smarter-sorting/security/smarter-sorting-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smarter-sorting-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smarter-sorting/security/smarter-sorting-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/smarter-sorting-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smarter-sorting/security/smarter-sorting-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smarter-sorting-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/smarter-sorting/lifecycle/smarter-sorting-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smarter-sorting-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/smarter-sorting/plans/smarter-sorting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarter-sorting-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/smarter-sorting/llms/smarter-sorting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smarter-sorting-llms.txt
- group: agent
  href: https://artifacts.apis.io/smarter-sorting/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/smarter-sorting/terms/smarter-sorting-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smarter-sorting-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smarter-sorting/privacy/smarter-sorting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smarter-sorting-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smarter-sorting/compliance/smarter-sorting-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smarter-sorting-compliance.yml
- group: other
  href: https://artifacts.apis.io/smarter-sorting/eligibility/smarter-sorting-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smarter-sorting-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smarter-sorting/ai-preferences/smarter-sorting-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smarter-sorting-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smarter-sorting/data-license/smarter-sorting-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smarter-sorting-data-license.yml
created: '2026-08-28'
description: Smarter Sorting (which rebranded as SmarterX in 2023 and now operates as part of Syndigo) is an Austin, Texas product-intelligence and regulatory-classification company serving retailers, consumer-goods brands and the logistics industry. Its Smarter-1 platform takes a customer's product catalog — at minimum a UPC and a product name — and returns machine-generated regulatory classifications covering hazardous-waste handling (RCRA waste codes and state waste codes), transport of dangerous goods (DOT, IATA and IMDG hazard classes, UN numbers, packing groups and proper shipping names), NFPA 704 fire-diamond ratings, lithium-battery attributes and UN 38.3 documentation, so that a retailer can decide whether an item may be sold, shipped, donated, recycled, reclaimed or must be disposed of as regulated waste. The company publishes a public Customer Classification API (OpenAPI 3.1.0) alongside its Back of Store Solution (BOSS) platform, a developer portal, a staging environment and
  a public status page.
finops:
- has_sources: true
  method: derived
  name: Smarter Sorting Finops
  primary_unit: ''
  service_category: ''
  slug: smarter-sorting-finops
  template: true
image: https://portal.smartersorting.com/assets/imgs/logo-ss-color.svg
layout: provider
modified: '2026-08-28'
name: Smarter Sorting
nav: Providers
network: true
overview: 'Smarter Sorting publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Api(.*) API, Assets(.*) API, Docs(.*) API, and 1 more. Tagged areas include Company, Product Data, Regulatory Compliance, Hazardous Waste, and Retail.


  The Smarter Sorting catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Smarter Sorting''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: Smarter Sorting Plans Pricing
  plan_count: 0
  slug: smarter-sorting-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Smarter Sorting Rate Limits
  slug: smarter-sorting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Smarter Sorting API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: smarter-sorting-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 50.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smarter-sorting/smarter-sorting-2026-09-02T155912.png
security:
- kind: authentication
  name: Smarter Sorting Authentication
  slug: smarter-sorting-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smarter Sorting Domain Security
  slug: smarter-sorting-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Smarter Sorting Vulnerability Disclosure
  slug: smarter-sorting-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Smarter Sorting Trust Center
  slug: smarter-sorting-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: smarter-sorting-classify-product-catalog
  slug: smarter-sorting-classify-product-catalog
  url: https://artifacts.apis.io/smarter-sorting/skills/smarter-sorting-classify-product-catalog.md
- name: smarter-sorting-update-product-attributes
  slug: smarter-sorting-update-product-attributes
  url: https://artifacts.apis.io/smarter-sorting/skills/smarter-sorting-update-product-attributes.md
slug: smarter-sorting
tags:
- Company
- Product Data
- Regulatory Compliance
- Hazardous Waste
- Retail
- Consumer Goods
- Supply Chain
- Sustainability
- Dangerous Goods
- Product Classification
website: https://www.smartersorting.com/
---
