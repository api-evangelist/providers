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
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.myome.com/0/
  baseurl_source: declared
  description: Institution onboarding and institution-scoped operations (requisitions, orders, campaigns).
  name: MyOme Institutional Interface API
  slug: myome-institutional-interface-api
- baseURL: https://api.myome.com/0/
  baseurl_source: declared
  description: Submit, list, and fetch requisitions and orders; get order results; list re-requisitionable products.
  name: MyOme Requisitions and Orders API
  slug: myome-requisitions-and-orders-api
- baseURL: https://api.myome.com/0/
  baseurl_source: declared
  description: Reference data—orderable products and consent types (general and product-specific).
  name: MyOme Resources API
  slug: myome-resources-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/myome/capabilities/myome-capability-edges.yml
  title: MyOme Business Capability Map
  type: CapabilityMap
  url: capabilities/myome-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/myome/overlays/myome-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/myome-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/myome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://myome.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.myome.com/0/ui/
- group: docs
  title: ''
  type: APIReference
  url: https://api.myome.com/0/ui/
- group: operate
  title: ''
  type: Support
  url: https://myome.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://myome.com/resources/faq
- group: company
  title: ''
  type: Blog
  url: https://myome.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myome
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myome.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myome.com/legal/privacy-notice
- group: start
  title: ''
  type: SignUp
  url: https://providers.myome.com/
- group: start
  title: ''
  type: Login
  url: https://patients.myome.com/
- group: auth
  title: ''
  type: Compliance
  url: https://myome.com/about-us/privacy-and-security
- group: commercial
  href: https://artifacts.apis.io/myome/plans/myome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/myome/rate-limits/myome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/myome-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/myome/packages/myome-packages.yml
  title: ''
  type: Packages
  url: packages/myome-packages.yml
- group: agent
  href: https://artifacts.apis.io/myome/llms/myome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myome-llms.txt
- group: auth
  href: https://artifacts.apis.io/myome/security/myome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myome-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/myome/terms/myome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myome/privacy/myome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/myome/compliance/myome-compliance.yml
  title: ''
  type: Attestations
  url: compliance/myome-compliance.yml
- group: other
  href: https://artifacts.apis.io/myome/eligibility/myome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myome-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/myome/data-license/myome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/myome-data-license.yml
created: '2026-08-26'
description: 'MyOme is a CLIA-certified and CAP-accredited clinical laboratory in Menlo Park, California that builds a whole-genome analysis platform for inherited disease risk. A single patient sample is sequenced once and re-interpreted over time to produce clinically actionable reports: Single-Gene Risk, Medication Response (pharmacogenomics), and cross-ancestry Integrated Polygenic Risk Scores (iPRS) for breast cancer, coronary artery disease, prostate cancer and type 2 diabetes, alongside a rare-disease portfolio spanning genome, exome and copy-number analysis. MyOme publishes a partner-facing REST API (OpenAPI 3.0.2, version 2.51.0) at api.myome.com that lets institutional clients list orderable products, submit sequencing requisitions, track requisition and order status, and retrieve results including sequencing data, structured interpretation data and PDF reports. Authorization is bearer JWT issued by MyOme''s Keycloak at auth.myome.com using partner-specific credentials, and a separate
  external sandbox instance (api.sbx.myome.com) is published for partner testing and development.'
finops:
- has_sources: true
  method: derived
  name: MyOme Finops
  primary_unit: ''
  service_category: ''
  slug: myome-finops
  template: true
image: https://myome.com/ext/myome.png
layout: provider
modified: '2026-08-26'
name: MyOme
nav: Providers
network: true
overview: 'MyOme publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Institutional Interface API, Requisitions and Orders API, and Resources API. Tagged areas include Company, Genomics, Healthcare, Clinical Laboratory, and Whole Genome Sequencing.


  The MyOme catalog on APIs.io includes 1 Spectral governance ruleset.


  MyOme''s developer surface includes documentation, API reference, support, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: MyOme Plans Pricing
  plan_count: 0
  slug: myome-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: MyOme Rate Limits
  slug: myome-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: MyOme API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 4
  slug: myome-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 43.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/myome/myome-2026-09-02T150707.png
security:
- kind: authentication
  name: MyOme Authentication
  slug: myome-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MyOme Domain Security
  slug: myome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: myome-order-genomic-test
  slug: myome-order-genomic-test
  url: https://artifacts.apis.io/myome/skills/myome-order-genomic-test.md
- name: myome-track-order-and-retrieve-report
  slug: myome-track-order-and-retrieve-report
  url: https://artifacts.apis.io/myome/skills/myome-track-order-and-retrieve-report.md
slug: myome
tags:
- Company
- Genomics
- Healthcare
- Clinical Laboratory
- Whole Genome Sequencing
- Precision Medicine
- Bioinformatics
- Polygenic Risk Scores
- Pharmacogenomics
- Rare Disease
- Diagnostics
- Life Sciences
website: https://myome.com/
---
