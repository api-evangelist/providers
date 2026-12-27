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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.ailylabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ailylabs.com/news-and-insights
- group: operate
  title: ''
  type: Support
  url: https://www.ailylabs.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ailylabs.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/aily-labs/conformance/aily-labs-conformance.yml
  title: ''
  type: Compliance
  url: conformance/aily-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/aily-labs/conformance/aily-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aily-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aily-labs/security/aily-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aily-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aily-labs/llms/aily-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aily-labs-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ailylabs
- group: other
  href: https://artifacts.apis.io/aily-labs/privacy/aily-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aily-labs-privacy-policy.yml
created: '2026-07-17'
description: Aily Labs is a Munich-based enterprise AI company that builds an AI Decision Intelligence Suite — a platform that connects siloed internal and external data to deliver real-time, explainable predictions and recommendations across Finance, R&D, Supply Chain, Manufacturing, Quality, Go-To-Market, Procurement, and People functions. The suite ships with 300+ validated predictive models and an iOS app, and is deployed across Healthcare & Life Sciences, Consumer Goods, Luxury & Fashion, Media & Tech, Retail, and Services (clients include Sanofi). Aily Labs is a portfolio company of Insight Partners. It exposes no public developer API; this profile captures the company's corporate, security, and compliance surface.
image: https://cdn.prod.website-files.com/6864b57739ca91579dd424dd/68a495ea4e0ab80802f37c86_open-graph-image-home.jpg
layout: provider
modified: '2026-07-17'
name: Aily Labs
nav: Providers
network: true
overview: 'Aily Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Artificial Intelligence, and Decision Intelligence.


  Aily Labs'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aily-labs/aily-labs-2026-07-25T195353.png
security:
- kind: domain-security
  name: Aily Labs Domain Security
  slug: aily-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aily-labs
tags:
- Company
- Healthcare
- Life Sciences
- Artificial Intelligence
- Decision Intelligence
- Enterprise Software
- Predictive Analytics
- Supply Chain
- Munich
website: https://www.ailylabs.com/
---
