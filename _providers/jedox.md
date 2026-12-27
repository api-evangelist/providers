---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jedox/security/jedox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jedox-domain-security.yml
- group: start
  title: Jedox Knowledge Base
  type: DeveloperPortal
  url: https://knowledgebase.jedox.com
- group: docs
  title: Jedox Knowledge Base and Documentation
  type: Documentation
  url: https://knowledgebase.jedox.com
- group: operate
  title: Jedox Support
  type: Support
  url: https://www.jedox.com/en/services/support/
- group: company
  title: Jedox Blog
  type: Blog
  url: https://www.jedox.com/en/blog/
- group: commercial
  title: Subscriptions and Packages
  type: Pricing
  url: https://www.jedox.com/en/platform/pricing/
- group: start
  title: Jedox Free Trial
  type: SignUp
  url: https://www.jedox.com/en/trial/
- group: commercial
  title: Jedox Legal Information
  type: TermsOfService
  url: https://www.jedox.com/en/legal/
- group: commercial
  title: Jedox Data Protection Policy
  type: PrivacyPolicy
  url: https://www.jedox.com/en/data-protection-policy/
- group: auth
  title: Jedox Trust Center (UpGuard)
  type: TrustCenter
  url: https://trust.jedox.com/
- group: company
  title: Jedox
  type: Website
  url: https://www.jedox.com/
- group: agent
  href: https://artifacts.apis.io/jedox/llms/jedox-llms.txt
  title: Jedox llms.txt
  type: LLMsTxt
  url: llms/jedox-llms.txt
- group: agent
  href: https://artifacts.apis.io/jedox/well-known/jedox-well-known.yml
  title: Jedox well-known discovery probe
  type: WellKnown
  url: well-known/jedox-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/jedox/terms/jedox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jedox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jedox/privacy/jedox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jedox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jedox/compliance/jedox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jedox-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/jedox/data-license/jedox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jedox-data-license.yml
created: '2026-07-17'
description: Jedox is an enterprise performance management (EPM) and financial planning & analysis (FP&A) software company headquartered in Freiburg, Germany. Its platform unifies planning, budgeting, AI-powered forecasting and scenario planning, financial consolidation, and management reporting on a multidimensional OLAP engine, connecting strategic, operational, and tactical plans to enable integrated business planning (IBP) across finance, sales, HR, and operations. Jedox offers an Excel-like web modeling experience, Microsoft 365 add-ins, Canvas dashboards, a data-integration layer (Integrator) with prebuilt connectors, AI agents (JedoxAI), and a mobile app, delivered as a governed cloud platform. It is backed by Insight Partners and is profiled here in the API Evangelist network as a company/provider.
image: https://www.jedox.com/wp-content/uploads/2025/09/homepage-social-en.jpg
layout: provider
modified: '2026-07-19'
name: Jedox
nav: Providers
network: true
overview: 'Jedox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Performance Management, Financial Planning and Analysis, Budgeting and Forecasting, and Business Intelligence.


  Jedox''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jedox/jedox-2026-07-25T223119.png
security:
- kind: domain-security
  name: Jedox Domain Security
  slug: jedox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jedox Trust Center
  slug: jedox-trust-center
  summary_line: trust center published
slug: jedox
tags:
- Company
- Enterprise Performance Management
- Financial Planning and Analysis
- Budgeting and Forecasting
- Business Intelligence
- OLAP
- Integrated Business Planning
- Data Integration
- Reporting
- Analytics
website: https://www.jedox.com/
---
